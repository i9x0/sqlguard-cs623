protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = dataSource.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT status, created_at FROM accounts WHERE status IS NOT NULL");
    response.getWriter().println("ok");
}