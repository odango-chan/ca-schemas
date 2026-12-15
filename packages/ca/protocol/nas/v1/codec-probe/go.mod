module codecprobe

go 1.26.2

require (
	github.com/odango-chan/nas-codec v0.0.0
	google.golang.org/protobuf v1.36.12
)

// Point this at a checkout of odango-chan/nas-codec at commit 1ad5f90.
replace github.com/odango-chan/nas-codec => ../nas-codec-pinned
