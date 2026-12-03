protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String keyword = request.getHeader("keyword");
    List<?> res = session.createQuery("FROM Ticket WHERE status = '" + keyword + "'").list();
    response.getWriter().println("ok");
}