// Probe: load a NAS descriptor set with the pinned nas-codec and exercise
// Load -> Decode -> Encode. Usage:
//
//	codecprobe <descriptor.pb> [hexvector ...]
package main

import (
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"strings"

	nascodec "github.com/odango-chan/nas-codec"
	"google.golang.org/protobuf/proto"
	"google.golang.org/protobuf/reflect/protoreflect"
	"google.golang.org/protobuf/types/dynamicpb"
)

type loadReport struct {
	Descriptor     string         `json:"descriptor"`
	DescriptorSize int            `json:"descriptor_bytes"`
	Loaded         bool           `json:"loaded"`
	ErrorCode      string         `json:"error_code,omitempty"`
	ErrorMessage   string         `json:"error_message,omitempty"`
	ErrorRuleID    string         `json:"error_rule_id,omitempty"`
	ErrorField     string         `json:"error_field,omitempty"`
	SchemaVersion  string         `json:"schema_version,omitempty"`
	RegistryVer    uint32         `json:"registry_version,omitempty"`
	Messages       int            `json:"messages,omitempty"`
	Vectors        []vectorReport `json:"vectors,omitempty"`
	Exchange       map[string]any `json:"python_go_exchange,omitempty"`
}

type vectorReport struct {
	Hex        string `json:"hex"`
	Decoded    bool   `json:"decoded"`
	ErrorCode  string `json:"error_code,omitempty"`
	ErrorMsg   string `json:"error_message,omitempty"`
	RuleID     string `json:"error_rule_id,omitempty"`
	Field      string `json:"error_field,omitempty"`
	Message    string `json:"message_type,omitempty"`
	Fields     int    `json:"populated_fields,omitempty"`
	ProtoBytes int    `json:"protobuf_bytes,omitempty"`
	Encoded    bool   `json:"encoded"`
	EncodeErr  string `json:"encode_error,omitempty"`
	RoundTrip  bool   `json:"round_trip_equal"`
	OutHex     string `json:"encoded_hex,omitempty"`
}

func errInfo(err error) (code, rule, field, msg string) {
	msg = err.Error()
	var e *nascodec.Error
	if errors.As(err, &e) {
		code = string(e.Code)
		rule = e.RuleID
		field = e.Field
		if e.Message != "" {
			msg = e.Message
		}
	}
	return
}

func populated(msg proto.Message) int {
	n := 0
	msg.ProtoReflect().Range(func(_ protoreflect.FieldDescriptor, _ protoreflect.Value) bool {
		n++
		return true
	})
	return n
}

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "usage: codecprobe <descriptor.pb> [hexvector ...]")
		os.Exit(2)
	}
	descPath := os.Args[1]
	data, err := os.ReadFile(descPath)
	if err != nil {
		fmt.Fprintln(os.Stderr, "read descriptor:", err)
		os.Exit(2)
	}
	report := loadReport{Descriptor: descPath, DescriptorSize: len(data)}
	opts := nascodec.LoadOptions{}
	if v := strings.TrimSpace(os.Getenv("PROBE_ACCEPT_REGISTRY")); v != "" {
		for _, part := range strings.Split(v, ",") {
			var n uint32
			if _, err := fmt.Sscanf(strings.TrimSpace(part), "%d", &n); err == nil {
				opts.SupportedRegistryVersions = append(opts.SupportedRegistryVersions, n)
			}
		}
	}
	schema, err := nascodec.Load(data, opts)
	if err != nil {
		report.ErrorCode, report.ErrorRuleID, report.ErrorField, report.ErrorMessage = errInfo(err)
		enc, _ := json.MarshalIndent(report, "", "  ")
		fmt.Println(string(enc))
		os.Exit(0)
	}
	report.Loaded = true
	report.SchemaVersion = schema.SchemaVersion()
	report.RegistryVer = schema.RulesRegistryVersion()
	report.Messages = len(schema.Messages())

	ctx := map[string]bool{}
	if v := strings.TrimSpace(os.Getenv("PROBE_CONTEXT")); v != "" {
		for _, key := range strings.Split(v, ",") {
			ctx[strings.TrimSpace(key)] = true
		}
	}
	for _, hv := range os.Args[2:] {
		hv = strings.TrimSpace(hv)
		wire, herr := hex.DecodeString(strings.ReplaceAll(hv, " ", ""))
		vr := vectorReport{Hex: hv}
		if herr != nil {
			vr.ErrorMsg = "bad hex: " + herr.Error()
			report.Vectors = append(report.Vectors, vr)
			continue
		}
		decoded, derr := schema.Decode(wire, nascodec.DecodeOptions{})
		if derr != nil {
			vr.ErrorCode, vr.RuleID, vr.Field, vr.ErrorMsg = errInfo(derr)
			report.Vectors = append(report.Vectors, vr)
			continue
		}
		vr.Decoded = true
		vr.Message = decoded.MessageType.Meta.Name
		if pb, perr := proto.Marshal(decoded.Message); perr == nil {
			vr.ProtoBytes = len(pb)
		}
		vr.Fields = populated(decoded.Message)
		encoded, eerr := schema.Encode(decoded.Message, nascodec.EncodeOptions{Context: ctx})
		if eerr != nil {
			ec, er, ef, em := errInfo(eerr)
			vr.EncodeErr = strings.TrimSpace(ec + " " + er + " " + ef + " " + em)
		} else {
			vr.Encoded = true
			vr.OutHex = hex.EncodeToString(encoded)
			vr.RoundTrip = strings.EqualFold(vr.OutHex, strings.ReplaceAll(hv, " ", ""))
		}
		report.Vectors = append(report.Vectors, vr)
	}
	// Optional Python -> Go protobuf exchange: unmarshal a protobuf binary
	// produced by Python, then encode it through the engine.
	if pbFile := strings.TrimSpace(os.Getenv("PROBE_PB_FILE")); pbFile != "" {
		fullName := strings.TrimSpace(os.Getenv("PROBE_PB_MESSAGE"))
		pb, rerr := os.ReadFile(pbFile)
		exchange := map[string]any{"pb_file": pbFile, "message": fullName}
		if rerr != nil {
			exchange["error"] = rerr.Error()
		} else {
			mt, ok := schema.MessageByFullName(protoreflect.FullName(fullName))
			if !ok {
				exchange["error"] = "message not found in schema"
			} else {
				msg := dynamicpb.NewMessage(mt.Desc)
				if uerr := proto.Unmarshal(pb, msg); uerr != nil {
					exchange["error"] = "unmarshal: " + uerr.Error()
				} else {
					exchange["proto_bytes_in"] = len(pb)
					exchange["populated_fields"] = populated(msg)
					out, eerr := schema.Encode(msg, nascodec.EncodeOptions{Context: ctx})
					if eerr != nil {
						ec, er, ef, em := errInfo(eerr)
						exchange["encode_error"] = strings.TrimSpace(ec + " " + er + " " + ef + " " + em)
					} else {
						exchange["encoded_hex"] = hex.EncodeToString(out)
						exchange["encoded"] = true
					}
				}
			}
		}
		report.Exchange = exchange
	}
	enc, _ := json.MarshalIndent(report, "", "  ")
	fmt.Println(string(enc))
}
