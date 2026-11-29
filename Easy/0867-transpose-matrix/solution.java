class Solution {
    public int[][] transpose(int[][] matrix) {
        
        int n=matrix.length ;
        int k= matrix[0].length ;
        int[][] arr= new int[k][n] ;
        
        for (int i=0;i<n;i++) {
            
            for (int j=0;j<k;j++) {
                arr[j][i]=matrix[i][j] ;
            }
        }
        return arr ;
    }
}
