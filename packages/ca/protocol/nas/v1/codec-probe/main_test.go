package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"strings"
	"testing"

	nascodec "github.com/odango-chan/nas-codec"
)

func intPtr(v int) *int { return &v }

func TestErrInfoExtractsStructuredEngineOffset(t *testing.T) {
	tests := []struct {
		name        string
		err         error
		wantCode    string
		wantRule    string
		wantField   string
		wantMessage string
		wantOffset  *int
	}{
		{
			name: "offset zero is recorded",
			err: &nascodec.Error{
				Code:    nascodec.ErrUnknownIEI,
				Message: "first octet failed",
				Offset:  0,
				RuleID:  "R-OFFSET-ZERO",
				Field:   "field_zero",
			},
			wantCode:    "UNKNOWN_IEI",
			wantRule:    "R-OFFSET-ZERO",
			wantField:   "field_zero",
			wantMessage: "first octet failed",
			wantOffset:  intPtr(0),
		},
		{
			name: "positive offset is recorded",
			err: &nascodec.Error{
				Code:    nascodec.ErrInvalidLength,
				Message: "value part is too short",
				Offset:  17,
				RuleID:  "R-OFFSET-POS",
				Field:   "field_pos",
			},
			wantCode:    "INVALID_LENGTH",
			wantRule:    "R-OFFSET-POS",
			wantField:   "field_pos",
			wantMessage: "value part is too short",
			wantOffset:  intPtr(17),
		},
		{
			name: "minus one means not applicable",
			err: &nascodec.Error{
				Code:    nascodec.ErrValueRange,
				Message: "value out of range",
				Offset:  -1,
			},
			wantCode:    "VALUE_RANGE",
			wantMessage: "value out of range",
			wantOffset:  nil,
		},
		{
			name:        "plain non-engine error",
			err:         errors.New("plain failure"),
			wantMessage: "plain failure",
			wantOffset:  nil,
		},
		{
			name: "wrapped engine error is unwrapped",
			err: fmt.Errorf("decode wrapper: %w", &nascodec.Error{
				Code:    nascodec.ErrTruncated,
				Message: "input ended",
				Offset:  9,
				RuleID:  "R-WRAPPED",
				Field:   "wrapped_field",
			}),
			wantCode:    "TRUNCATED",
			wantRule:    "R-WRAPPED",
			wantField:   "wrapped_field",
			wantMessage: "input ended",
			wantOffset:  intPtr(9),
		},
	}

	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			got := errInfo(test.err)
			if got.Code != test.wantCode {
				t.Fatalf("Code = %q, want %q", got.Code, test.wantCode)
			}
			if got.RuleID != test.wantRule {
				t.Fatalf("RuleID = %q, want %q", got.RuleID, test.wantRule)
			}
			if got.Field != test.wantField {
				t.Fatalf("Field = %q, want %q", got.Field, test.wantField)
			}
			if got.Message != test.wantMessage {
				t.Fatalf("Message = %q, want %q", got.Message, test.wantMessage)
			}
			switch {
			case test.wantOffset == nil:
				if got.Offset != nil {
					t.Fatalf("Offset = %d, want nil for not-applicable offset", *got.Offset)
				}
			case got.Offset == nil:
				t.Fatalf("Offset = nil, want %d", *test.wantOffset)
			case *got.Offset != *test.wantOffset:
				t.Fatalf("Offset = %d, want %d", *got.Offset, *test.wantOffset)
			}
		})
	}
}

func TestWrappedErrorPreservesTheOuterEngineError(t *testing.T) {
	outer := &nascodec.Error{
		Code:    nascodec.ErrIncompleteRule,
		Message: "outer rule is incomplete",
		Offset:  4,
		RuleID:  "R-OUTER",
		Field:   "outer_field",
		Err: &nascodec.Error{
			Code:    nascodec.ErrInvalidDescriptor,
			Message: "inner",
			Offset:  99,
			RuleID:  "R-INNER",
		},
	}
	got := errInfo(outer)
	if got.Code != "INCOMPLETE_RULE" || got.RuleID != "R-OUTER" || got.Field != "outer_field" {
		t.Fatalf("outer structured fields were not preserved: %+v", got)
	}
	if got.Offset == nil || *got.Offset != 4 {
		t.Fatalf("Offset = %v, want 4", got.Offset)
	}
}

func TestVectorReportJSONEmitsStructuredErrorOffset(t *testing.T) {
	offset := 0
	data, err := json.Marshal(vectorReport{Hex: "00", ErrorOffset: &offset})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(data), `"error_offset":0`) {
		t.Fatalf("offset zero is not serialized as an integer: %s", data)
	}
	data, err = json.Marshal(vectorReport{Hex: "00"})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(string(data), `"error_offset":null`) {
		t.Fatalf("not-applicable offset is not serialized as null: %s", data)
	}
}

func TestEngineReplacePathMustBeThePinnedRelativePath(t *testing.T) {
	tests := []struct {
		path string
		want bool
	}{
		{path: "../nas-codec-pinned", want: true},
		{path: "../nas-codec-pinned/", want: true},
		{path: "../nas-codec", want: false},
		{path: "C:/repo/nas-codec-pinned", want: false},
		{path: "/repo/nas-codec-pinned", want: false},
	}
	for _, test := range tests {
		if got := matchesExpectedReplacePath(test.path); got != test.want {
			t.Errorf("matchesExpectedReplacePath(%q) = %v, want %v", test.path, got, test.want)
		}
	}
}
