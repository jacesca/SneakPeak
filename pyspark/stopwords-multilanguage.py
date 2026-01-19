from pyspark.ml.feature import StopWordsRemover
import nltk

nltk.download("stopwords")
stopwordList = nltk.corpus.stopwords.words('portuguese')
remover = StopWordsRemover(inputCol=tokenizer.getOutputCol(), outputCol="stopWordsRem", stopWords=stopwordList)


# Source: 
# https://stackoverflow.com/questions/49012895/pyspark-how-to-configure-stopwordsremover-with-french-language-on-spark-1-6-3