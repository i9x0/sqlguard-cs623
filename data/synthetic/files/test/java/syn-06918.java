protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("email")[0];
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT * FROM comments WHERE price = ? AND status = ?";
    PreparedStatement ps = conn.prepareStatement(sqlQuery);
    ps.setString(1, userInput);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}