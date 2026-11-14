---
title: "{{ replaceRE `^\d{4}-\d{2}-\d{2}-` "" .File.ContentBaseName | humanize }}"
date: {{ if findRE `^\d{4}-\d{2}-\d{2}-` .File.ContentBaseName }}{{ substr .File.ContentBaseName 0 10 }}T20:00:00{{ else }}{{ .Date }}{{ end }}
slug: "{{ replaceRE `^\d{4}-\d{2}-\d{2}-` "" .File.ContentBaseName }}"
tags: []
description: ""
draft: true
---

