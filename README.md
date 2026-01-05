# Python Playlist Manager (Doubly Linked List)

A simple console-based music playlist manager built in Python using a **doubly linked list**.

This project demonstrates how to implement and use a custom doubly linked list to manage a playlist with operations like adding, removing, and navigating between songs.

---

## Features

- Add songs to the playlist  
- Remove songs by name  
- Move to the **next** song  
- Move to the **previous** song  
- Display the full playlist with the **currently playing** song highlighted  

---

## Data Structure

- Each song is stored in a `Node` with:
  - `song` – the song name
  - `next` – pointer to the next song
  - `prev` – pointer to the previous song

- The `Playlist` class maintains:
  - `head` – first song
  - `tail` – last song
  - `current` – the song currently being played

This is a practical example of how doubly linked lists work in real scenarios.

