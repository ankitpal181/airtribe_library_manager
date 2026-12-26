# Library Manager

A small Python project demonstrating object-oriented programming concepts through a library system.

## Concepts and Q&A

### Why is `LibraryItem` abstract?

`LibraryItem` defines a shared interface for library items, but each item type can calculate late fees differently. Its abstract `late_fee()` method requires concrete subclasses such as `Book`, `Magazine`, and `DVD` to provide their own implementation. If `DVD` does not implement `late_fee()`, Python raises:

```text
TypeError: Can't instantiate abstract class DVD without an implementation for abstract method 'late_fee'
```

### What happens if you read `item.__available` from outside the class?

Python name-mangles the double-underscore attribute to `_LibraryItem__available`, so accessing `item.__available` externally raises an `AttributeError`. Use `is_available()` to check availability through the class's public interface instead of accessing its internal attribute directly.

### What's the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by all library items and counts how many have been created. `self.title` is an instance attribute that stores the title of one specific item.
