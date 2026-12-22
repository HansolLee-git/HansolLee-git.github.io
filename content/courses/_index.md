---
title: Courses
summary: Lecture notes organized by course
type: landing

cascade:
  - target:
      path: '{/courses/*/**}'
    type: docs
    params:
      show_breadcrumb: true
      math: true

sections:
  - block: collection
    id: courses
    content:
      title: Courses
      text: Lecture notes I've written up, organized by course and topic.
      filters:
        tag: Course
        kinds:
          - section
    design:
      view: article-grid
      show_read_time: false
      show_date: false
      show_read_more: false
      columns: 2
---
