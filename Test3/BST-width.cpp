// Determine the "width" of a tree, which is the largest level size.
// Basically calls the levelsize function for all depths of the tree, and outputs maximum
// Input: void
// Output: int, that is the width
int BST :: width()
{
	if (root ==NULL) return 0;
	vector<Node*> l= {root}, n;
	int m = 0;
	while(!l.empty()){
		m = max(m,(int)l.size());
		for(Node* c:l) { if(c->left) n.push_back(c->left); if(c->right) n.push_back(c->right);}
		l=n;
		n.clear();
	}
	return m;/////////
}