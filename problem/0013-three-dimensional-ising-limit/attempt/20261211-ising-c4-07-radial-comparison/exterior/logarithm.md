# 带边常数与一个无参数的对数项

Lacia，ising-07。采用[无穷远源虚移 (1)–(5)](imaginary.md)及其候选输入。$X$ 是任一实际归一切线，$U=B^{-1}\Lambda_X$。取 $u_h=P_h\xi(0)$，$P$ 为单个水平轴的自伴平移动量，$F(a,h)=\langle u_h,e^{aP}U\rangle$，$0<a<1$。$F(a,0)$ 先由 $h\downarrow0$ 定义。

## 结论

存在实常数 $c_X$，一致有界，使 $q=1-a$、$q+h$ 充分小时，
$$
 \boxed{\qquad
          F(a,h)=-\tfrac12\log(q+h)+c_X
                         +O\big((q+h)^{3/4-\beta}\big),
                 \qquad h\ge0 .
        \qquad}                                                      \tag{1}
$$
不要求高度和水平带宽的比有界。特别对主端[带边检测](../ground/horizon.md)的 $\theta_s=\tanh s$，$h_s=\sqrt{1+\operatorname{sech}^2s}-1$，
$$
           F(\theta_s,h_s)
                     =s+c_X-\log 2+O(e^{-(3/2-2\beta)s}) .          \tag{2}
$$
此处输入是预解像本身，尚未将任一时长的 $B$ 热流施于它。

## 调整特征线

取 $a$ 接近一，$q>0$。由[虚移稿 (4)](imaginary.md)对 $h$ 的微分式，$h\downarrow0$ 时 $\partial_h F$ 有极限 $-1/(1-a^2)$。确实 $R(a,h)$ 趋零，$h|\partial_a F|\le C_a h g(h)$ 也趋零。这给 $F(a,0)$ 的存在。令
$$
 \begin{aligned}
   D(a,h)&=F(a,h)+\tfrac12\log(q+h),\\
   \tau(a)&=(a^2-1)/2-\log a .
 \end{aligned}
$$
$\tau(a)\asymp q^2$，$\tau'(a)=-(1-a^2)/a$。从 $(a,h)$ 开始增大高度到 $u$ 时取 $a_u$ 为
$$
                 \tau(a_u)=\tau(a)+u^2-h^2 .
$$
只取到足够小的固定 $u_*>0$，$q+h\le u_*/4$，于是 $a_u$ 都在 $1/2$ 至一之间。$\frac d{du}a_u=-2a_u u/(1-a_u^2)$。由虚移方程，
$$
        \frac d{du}D(a_u,u)=J(a_u,u),\qquad
        J(a,u)=\frac{R(a,u)-q(q/2+u)/(q+u)}{1-a^2}.
                                                                    \tag{3}
$$
其中 $q$ 总按当前自变量 $a$ 取值。特别 (4)–(5) 及滑动幂给
$$
 \begin{aligned}
        |J(a,u)|&\le C\big(1+q^{-5/4}u^{1-\beta}\big),\\
        |\partial_a J(a,u)|&\le C\big(q^{-1}+q^{-9/4}u^{1-\beta}\big).
 \end{aligned}                                                       \tag{4}
$$

## 与通到角点的轨道比较

令 $b_u$ 满足 $\tau(b_u)=u^2$，取
$$
           c_X=D(b_{u_*},u_*)-\int_0^{u_*}J(b_u,u)\,du .
$$
积分绝对收敛，因为 $1-b_u\asymp u$，首行给 $C(1+u^{-1/4-\beta})$，而 $\beta<3/4$。端点 $D(b_{u_*},u_*)$ 由虚移上盖一致有界。置 $\rho=q+h$，从 (3) 得
$$
           D(a,h)=D(a_{u_*},u_*)-\int_h^{u_*}J(a_u,u)\,du .
$$
终点参数相差 $O(\rho^2)$，其对 $D$ 的影响同阶，由虚移稿 (1) 在固定带内的动量上盖。对 $h\le u\le2\rho$，有 $1-a_u\gtrsim\sqrt{u^2-h^2}$，故原积分在这一段绝对值至多
$$
            C\rho+C\int_h^{2\rho} (u^2-h^2)^{-5/8}u^{1-\beta}\,du
                       \le C'\rho^{3/4-\beta}.
$$
最后一步可令 $v=\sqrt{u^2-h^2}$，积分变为 $\int v^{-1/4}(v^2+h^2)^{-\beta/2}dv$，上端小于 $2\rho$。极限轨道在 $[0,2\rho]$ 同样。在 $2\rho\le u\le u_*$，两份 $1-a_u,1-b_u$ 都与 $u$ 可比，$|a_u-b_u|\le C\rho^2/u$。因此按 (4) 次行，
$$
    \int_{2\rho}^{u_*}|J(a_u,u)-J(b_u,u)|\,du
               \le C\rho^2\int_{2\rho}^{u_*}(u^{-2}+u^{-9/4-\beta})\,du
               \le C'\rho^{3/4-\beta}.
$$
这证明 (1)。最后 $1-\theta_s+h_s=4e^{-2s}(1+O(e^{-2s}))$，给 (2)。这里 $3/4$ 的严格余量来自无穷远预解像的虚移上盖，不能只用水平解析性逐个固定参数积分至边。
