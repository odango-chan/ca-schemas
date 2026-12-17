module codecprobe

go 1.26.2

require (
	github.com/odango-chan/nas-codec v0.0.0
	google.golang.org/protobuf v1.36.12
)

// Point this at the pinned checkout of odango-chan/nas-codec. The authoritative
// commit pin is engine-pin.json; build-probe.ps1 verifies both before building.
replace github.com/odango-chan/nas-codec => ../nas-codec-pinned
