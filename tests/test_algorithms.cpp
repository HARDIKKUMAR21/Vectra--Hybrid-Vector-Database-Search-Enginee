// Algorithm-level regression checks for the original Vectra engine.
// The server implementation is included with its entry point renamed.
#define main vectra_server_main
#include "../src/main.cpp"
#undef main
#include <cassert>

int main() {
    const std::vector<float> x = {1.0f, 0.0f};
    const std::vector<float> y = {0.0f, 1.0f};
    assert(std::abs(euclidean(x, y) - std::sqrt(2.0f)) < 1e-5f);
    assert(std::abs(cosine(x, y) - 1.0f) < 1e-5f);
    assert(std::abs(cosine(x, x)) < 1e-5f);
    assert(std::abs(manhattan(x, y) - 2.0f) < 1e-5f);

    BM25Index bm25;
    bm25.addDocument(1, "binary search tree algorithm");
    bm25.addDocument(2, "pizza recipe");
    auto scores = bm25.scoreQuery("binary tree");
    assert(scores.count(1) == 1);
    assert(scores.count(2) == 0);
    bm25.removeDocument(1);
    assert(bm25.scoreQuery("binary tree").empty());

    VectorDB db(DIMS);
    const auto dist = getDistFn("cosine");
    const auto tree = localSemanticEmbed("binary search tree algorithm", DIMS);
    const int tree_id = db.insert("binary search tree algorithm", "cs", tree, dist);
    db.insert("pizza and pasta recipe", "food", localSemanticEmbed("pizza and pasta recipe", DIMS), dist);
    db.insert("matrix linear algebra", "math", localSemanticEmbed("matrix linear algebra", DIMS), dist);

    for (const auto& algo : {"bruteforce", "kdtree", "hnsw"}) {
        const auto found = db.search(tree, 2, "cosine", algo, "binary search tree", 1.0f);
        assert(!found.hits.empty());
        assert(found.hits[0].id == tree_id);
    }
    const auto filtered = db.search(tree, 3, "cosine", "hnsw", "binary tree", 0.5f, "cs");
    assert(!filtered.hits.empty());
    for (const auto& hit : filtered.hits) assert(hit.cat == "cs");
    assert(db.remove(tree_id));
    assert(db.size() == 2);

    std::cout << "Algorithm tests passed: distance functions, BM25, nearest-neighbor search, category filtering and deletion.\n";
    return 0;
}
