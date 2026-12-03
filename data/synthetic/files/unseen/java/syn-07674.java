protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("uid")[0];
    List<?> res = session.createQuery("FROM Post WHERE created_at = '" + value + "'").list();
    response.getWriter().println("ok");
}