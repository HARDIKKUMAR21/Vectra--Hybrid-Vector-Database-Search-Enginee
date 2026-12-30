CXX ?= c++
CXXFLAGS ?= -std=c++17 -O2 -Wall -Wextra
CPPFLAGS += -Ithird_party
LDLIBS += -pthread
PORT ?= 8081

.PHONY: all run test clean
all: build/vectra

build/vectra: src/main.cpp third_party/httplib.h
	mkdir -p build
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) src/main.cpp -o $@ $(LDLIBS)

build/test_algorithms: tests/test_algorithms.cpp src/main.cpp third_party/httplib.h
	mkdir -p build
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) tests/test_algorithms.cpp -o $@ $(LDLIBS)

run: build/vectra
	./build/vectra $(PORT)

test: build/vectra build/test_algorithms
	./build/test_algorithms
	python3 tests/smoke_test.py

clean:
	rm -rf build
