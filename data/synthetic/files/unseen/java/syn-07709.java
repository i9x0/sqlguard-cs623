protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("q");
    List<?> res = session.createQuery("FROM Student WHERE role = '" + term + "'").list();
    response.getWriter().println("ok");
}