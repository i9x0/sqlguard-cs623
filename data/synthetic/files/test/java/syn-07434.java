protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("orderId");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    ResultSet rs = st.executeQuery("SELECT id FROM courses WHERE city = '" + term + "'");
    response.getWriter().println("ok");
}