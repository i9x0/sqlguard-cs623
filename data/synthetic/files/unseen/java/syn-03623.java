protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("pid")[0];
    List<?> res = session.createQuery("FROM Invoice WHERE phone = '" + term + "'").list();
    response.getWriter().println("ok");
}