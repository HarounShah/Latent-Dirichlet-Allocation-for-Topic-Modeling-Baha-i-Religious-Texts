# Term Frequency - Inverse Document Frequency
# Thursday June 12th, 2025

# When dividing a matrix by a row in R, the first row of the matrix gets divided
# by the first entry of the dividing row, then the second by the second....

# Reading in the Data
dtm = read.csv("dtmatrix.csv")
dtmatrix = as.matrix(dtm)
D = nrow(dtmatrix)
V = ncol(dtmatrix)

# Finding Term Frequencies
rowsums = rowSums(dtmatrix)

termfrequencymatrix = dtmatrix / rowsums

tfs = rep(0, V); names(tfs) = colnames(dtmatrix)

for (v in 1:V) tfs[v] = mean(termfrequencymatrix[, v][termfrequencymatrix[, v] > 0])
#tfs[1:10]

# Finding TF-IDFs

idfs = log2(D/colSums(dtmatrix > 0))
tfidfs = tfs * idfs
#tfidfs[1:10]
#summary(tfidfs)

#==============================================================================#

# Using tapply()

values = as.vector(dtmatrix)
i <- rep(1:D, times = V)
j <- rep(1:V, each = D)
tfs2 = values[values != 0] / rowsums[i[values != 0]]
tfidfs2 = tapply(tfs2, j[values != 0], mean) * log2(D/colSums(dtmatrix > 0))
names(tfidfs2) <- colnames(dtmatrix)[as.integer(names(tfidfs2))]
#tfidfs2[1:10]
summary(tfidfs2)

# Sorting by Highest TF-IDF
sort(tfidfs, decreasing = TRUE)[1:10]
sort(tfidfs2, decreasing = TRUE)[1:10]

