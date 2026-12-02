#!/usr/bin/env bash
# Sends a steady trickle of traffic so the dashboards have data.
# Stop with Ctrl+C.
while true; do
  curl -s -o /dev/null http://localhost:8000/
  curl -s -o /dev/null http://localhost:8000/slow
  curl -s -o /dev/null http://localhost:8000/flaky
  sleep 0.5
done
