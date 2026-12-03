protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String uid = request.getHeader("uid");
    List<?> res = session.createQuery("FROM Payment WHERE score = '" + uid + "'").list();
    response.getWriter().println("ok");
}