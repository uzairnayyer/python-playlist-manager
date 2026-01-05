class Node:
    def __init__(self, song_name):
        self.song = song_name
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_song(self, song_name):
        new_node = Node(song_name)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        print(f"Added: {song_name}")

    def remove_song(self, song_name):
        temp = self.head

        while temp:
            if temp.song == song_name:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev
                else:
                    self.tail = temp.prev

                if temp == self.current:
                    self.current = temp.next or temp.prev

                print(f"Removed: {song_name}")
                return
            temp = temp.next
        print("Song not found!")

    def play_next(self):
        if self.current and self.current.next:
            self.current = self.current.next
            print(f"Now Playing: {self.current.song}")
        else:
            print("No next song!")

    def play_previous(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            print(f"Now Playing: {self.current.song}")
        else:
            print("No previous song!")

    def display(self):
        if not self.head:
            print("Playlist is empty!")
            return

        print("\n--- PLAYLIST ---")
        temp = self.head
        while temp:
            if temp == self.current:
                print(f"  ▶ {temp.song} [NOW PLAYING]")
            else:
                print(f"    {temp.song}")
            temp = temp.next
        print()

def main():
    playlist = Playlist()

    playlist.add_song("Bachpan")
    playlist.add_song("Piya Daikho")
    playlist.add_song("Tere Pyaar Main")
    playlist.add_song("O Yaara")

    while True:
        print("\n1. Add Song")
        print("2. Remove Song")
        print("3. Next Song")
        print("4. Previous Song")
        print("5. Show Playlist")
        print("0. Exit")

        choice = input("\nChoice: ")

        if choice == "1":
            name = input("Song name: ")

            playlist.add_song(name)

        elif choice == "2":
            name = input("Song name: ")
            playlist.remove_song(name)

        elif choice == "3":
            playlist.play_next()

        elif choice == "4":
            playlist.play_previous()

        elif choice == "5":
            playlist.display()

        elif choice == "0":
            print("bye bye")
            break

if __name__ == "__main__":
    main()