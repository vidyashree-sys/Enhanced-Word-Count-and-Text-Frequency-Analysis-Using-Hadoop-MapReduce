# Enhanced Word Count and Text Frequency Analysis Using Hadoop MapReduce

## 1. Project Overview
This project implements an enhanced Word Count application using Java and Apache Hadoop MapReduce. It reads a text file, processes its words, counts their occurrences, and identifies the five most frequent words.

### Enhancements
1. Converts all words to lowercase (`Data` and `data` are counted together).
2. Removes punctuation and selected common stop words such as `is`, `the`, `in`, and `for`.
3. Uses a Python script to display the top five frequent words from Hadoop's reducer output.

**Execution mode:** Tested with Apache Hadoop 3.3.6 in standalone (local) mode in Google Colab. This is not a multi-node Hadoop cluster.

## 2. Objectives
- Understand the Hadoop MapReduce programming model.
- Implement Mapper and Reducer classes in Java.
- Normalize words by converting them to lowercase.
- Remove punctuation and selected stop words.
- Calculate word frequencies and identify the top five words.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Java 17 | Mapper and Reducer implementation |
| Apache Hadoop 3.3.6 | MapReduce execution |
| Python 3 | Top-five post-processing |
| Google Colab | Environment used for the successful test run |

## 4. Repository Structure

```text
Enhanced_WordCount_Hadoop/
├── src/
│   └── WordCount.java
├── input/
│   └── sample.txt
├── scripts/
│   └── top5_words.py
├── expected-output/
│   └── expected-output.txt
├── .gitignore
└── README.md
```

## 5. Working Principle

### Mapper
The Mapper reads each line, converts it to lowercase, splits it into tokens, removes punctuation, ignores selected stop words, and emits each remaining word as `(word, 1)`.

Example:
```text
Input:  Big data is useful.
Output: (big, 1), (data, 1), (useful, 1)
```

### Combiner
The Combiner performs local aggregation of word counts before values are sent to the Reducer. The same summing logic as the Reducer is used.

### Reducer
The Reducer receives a word and its values, adds the values, and writes the final count for that word.

### Top-five analysis
After Hadoop completes, the Python script reads `part-r-00000`, sorts by descending count, and prints the first five entries. If counts are equal, words are sorted alphabetically.

**Note:** Word counting is performed by Hadoop MapReduce in Java. Python is only used for post-processing the reducer output.

## 6. Sample Input
File: `input/sample.txt`

```text
Big data is changing the world.
Hadoop is used for big data processing.
Big data helps organizations analyze data.
Hadoop processes large amounts of data.
Data analysis is important in big data.
```

## 7. Requirements
- Java Development Kit (JDK) 17
- Apache Hadoop 3.3.6
- Python 3 (for top-five analysis)

Java, `javac`, Hadoop, and Python commands should be available in the terminal. Hadoop must be configured to use the installed Java version.

## 8. Execution Steps
The following commands assume that Hadoop is installed and configured and that the terminal is opened in the repository root directory.

### Step 1: Verify installations
```bash
java -version
javac -version
hadoop version
```

### Step 2: Compile the Java program
```bash
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build src/WordCount.java
```

### Step 3: Create the JAR file
```bash
jar -cvf wordcount.jar -C build .
```

### Step 4: Run the MapReduce job
Hadoop requires the output directory not to exist before the job starts. Remove an earlier output folder before rerunning:
```bash
rm -rf output_enhanced
hadoop jar wordcount.jar WordCount input output_enhanced
```

### Step 5: View Hadoop output
```bash
cat output_enhanced/part-r-00000
```

### Step 6: Display the top five words
Run from the repository root:
```bash
python3 scripts/top5_words.py
```
The script expects the reducer output at `output_enhanced/part-r-00000`.

## 9. Expected Output

### Hadoop reducer output
```text
amounts       1
analysis      1
analyze       1
big           4
changing      1
data          7
hadoop        2
helps         1
important     1
large         1
organizations 1
processes     1
processing    1
used          1
world         1
```

### Top five frequent words
```text
TOP 5 FREQUENT WORDS
data      7
big       4
hadoop    2
amounts   1
analysis  1
```
The fourth and fifth positions have equal counts. Alphabetical order is used to break ties.

## 10. Result
The application successfully processes the sample text using Hadoop MapReduce. It converts tokens to lowercase, removes punctuation and selected stop words, counts word frequencies, and displays the top five words.

For the included sample input:
- `data` — 7 occurrences
- `big` — 4 occurrences
- `hadoop` — 2 occurrences

## 11. Notes
- Hadoop creates the output directory during execution; do not create it manually.
- Delete `output_enhanced` before running the job again if it already exists.
- The stop-word list can be edited in `src/WordCount.java`.
- The expected output corresponds to the included sample input.
- This repository contains source code and sample/expected output, not Hadoop installation files or compiled JAR files.

## 12. Author Details
- **Name:** [Your Name]
- **USN:** [Your USN]
- **Department:** Computer Science and Engineering
- **College:** [Your College Name]

**Subject:** Big Data Analytics Lab
