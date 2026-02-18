// Determine the LCA (least common ancestor) of two int values (not two nodes). If either of the values is not present in the BST, output NULL.
// Otherwise, this outputs the LCA of the two values. 
// Input: int val1, int val2, for the two values 
// Output: pointer to the LCA. Output NULL if either val1 or val2 is not present in the tree
Node* BST :: lca(int val1, int val2)
{
	if(find(val1) == NULL || find(val2) == NULL){
		return NULL;
	}

	Node* curr = root;
	while(curr != NULL){
		if (val1 < curr->key && val2 < curr->key) curr= curr->left;
		else if (val1 > curr->key && val2 > curr->key) curr = curr->right;
		else return curr;
	}
	return NULL;
}

