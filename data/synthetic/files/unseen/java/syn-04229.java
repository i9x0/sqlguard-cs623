protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("status");
    List<?> res = session.createQuery("FROM Customer WHERE title = '" + input + "'").list();
    response.getWriter().println("ok");
}