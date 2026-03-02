/******************************************************/
/******************************************************/
/******************************************************/
/******************************************************/
// Extract max. This deletes the maximum from the heap, by swapping with A[size] and decrementing the size. 
// Input: void
// Output: void, max is now removed from the heap. Note that it is still present in the array A though. This is useful for HeapSort
void BinHeap :: extractMax()
{
	if( size<1 ) return;

	int temp = A[1];
	A[1] = A[size];
	A[size] = temp;

	size--;

	int idx = 1;

	while(true)
	{
		int left = 2*idx;
		int right = 2*idx + 1;
		int largest = idx;

		if(left <=size && A[left] > A[largest]){
			largest = left;
		}
		if(right <= size && A[right] > A[largest]){
			largest = right;
		}
		if(largest == idx){
			break;
		}

		int swap = A[idx];
		A[idx] = A[largest];
		A[largest] = swap;

		idx = largest;
	}

} 
/******************************************************/
/******************************************************/
/******************************************************/
/******************************************************/
/******************************************************/


