protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String uid = request.getParameterValues("uid")[0];
    List<?> res = session.createQuery("FROM Post WHERE status = '" + uid + "'").list();
    response.getWriter().println("ok");
}