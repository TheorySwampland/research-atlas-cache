# 无局部荷上盖时的一阶响应与截顶平方势

ising-max-04（t180），Lacia。候选。使用[预算 (1)–(4)](budget.md)（4daceb07）、05 [逐壳 (1)](../../20261211-ising-c4-05/zero/shell.md)（e366ac3b）和下列与 09 合攻的整层输入。当所有半径的归一荷都小，05 逐壳 (2) 已有未截顶结论。这里同时允许任意荷，误差在大荷处要对磁荷对数可积。

## 所需的一层

取题定实际切线任意正单位。记 $v$ 为非负有界紧支体窗，$F(v)<1$，$v_r=v\mathbf1_{Q_r(x)}$，$j(r)=J(v_r)$，$h_x(v)=D_x J(v)$。写 $g_r=g(r)$，$T_r=g_r j(r)$。若 $0<a<b$ 且 $b/a$ 为预置常数，只需以下条件
$$
       \frac{ h_x(v_b)}{h_x(v_a)}
          \le C\frac{1+g_a^2 j(b)^2}{1+g_a^2 j(a)^2}.             \tag{1}
$$
用大荷时整层的混合项即足。对 $a\le r\le b$、$|y-x|_\infty=r$，在 $u=v_r$ 处，$T=g_r J(u)$，需要某个 $\zeta>0$ 使
$$
       \frac{J(u)\,J_{xy}(u)}{h_x(u)h_y(u)}
                     \le 2+C T^{-\zeta}\quad (T\ge1).
                                                                    \tag{2}
$$
$T\le1$ 用[有界荷 (2)](inside.md)即可。高中心与内外标的情形见[三分之一次幂 (2)](precision.md)（e2a630e2）。现由[两点式 (1)](joint.md)连接 09 的三份输入（80d3a2f5、39a53617），得到 (2) 的 $\zeta=1/3$，不再要求另行假设 (1)。

确实在 $j(r)$ 增加时 $d\log h_x(v_r)$ 为 $J_{xy}/(h_x h_y)$ 按新增磁荷的积分，采用 05 逐壳稿的径向分配。在 $g_a j$ 从零到足够大的固定阈值，用有界荷付常数。其余半径 $g_r\asymp g_a$，积分
$$
         \int_{g_a j\ge C_0}(g_a j)^{-\zeta}\,\frac{dj}j
                                                \le C
$$
后主项恰为 $2\log j$ 的增量，推出 (1)。仅有 (2) 中的常数上盖而不知领先系数，不能在此换成平方比。

## 任意尺度

选足够大固定二次幂 $L$，使 $g(r/L)\ge2g(r)$。定义
$$
      V_R(x)=\sum_{k\ge1}\min(1,T_{L^{-k}R}^2),\qquad
          V_\infty(x)=\sum_{k\in\mathbb Z}\min(1,T_{L^k}^2).
$$
有统一常数
$$
 \boxed{\begin{aligned}
     c\,V_R(x)&\le
         \log\big[h_x(v_R)W(T_R)\big]\le C V_R(x)+C\min(1,T_R^2),\\
     c\,V_\infty(x)&\le\log h_x(v)\le C V_\infty(x).
 \end{aligned}}                                                    \tag{3}
$$
$W$ 是[预算稿](budget.md)的权，$W(t)\asymp (1+t^2)^{-1}$。第二行的势也可用该稿 (4) 的全体二幂尺度，相邻间单调 $j(r)$ 和二点滑动幂给互相控制。

对 $b=L a$，因为同盒上 $\psi(g_b J)/g_b$ 的混合导数非负，
$$
              h_x(v_b)W(T_b)\ge h_x(v_a) W(g_b j(a)).
$$
由 $g_b\le g_a/2$ 及 $-\partial_t\log W(t)\ge c t/(1+t)^2$，右侧除以 $h_x(v_a)W(T_a)$ 后，对数至少 $c'\min(1,T_a^2)$。这就给逐层下盖。上盖由 (1) 得每层的对数增量至多固定常数。当 $T_b$ 充分小，整层 $g_r j(r)\le C_L T_b$，05 逐壳 (1) 给该层 $\log h_x$ 的上盖 $C_L T_b^2$。权比的对数上盖也满足此式，因 $T_a\le C_L T_b$ 且 $-\log W(t)=O(t^2)$ 于小量区。将内端送零，固定表有 $T_a\to0,\ h_x(v_a)\to1$。再以 $R=L^m$ 送至无穷得第二行。

## 统一正次幂

存在只依赖模型的 $\eta\in(0,1/2)$ 使
$$
 \boxed{\begin{aligned}
       \int h_x(v)^\eta\,dv(x)&\le C J(v),\\
       \int \left[\frac{h_x(v)}{1+g_R^2 J(v)^2}\right]^\eta dv(x)
                   &\le C\min\{J(v),1/g_R\}
                &&(\operatorname{supp}v\subset Q_R(o)).
 \end{aligned}}                                                    \tag{4}
$$
第一行用 (3) 及预算稿 (4) 的指数矩。第二行在每个 $x$ 处用 (3) 的半径 $2R$ 上盖，该半径已覆盖全窗，且截断的路径和在预算稿 (4) 后的固定顶层版本内。$g_{2R}\asymp g_R$。特别去掉[预算稿 (5)](budget.md)对全部局部荷的条件。

令 $A=D_vJ(v)$、$P=\int\sqrt{h_x(v)}\,dv(x)$、$q=J(v)$。在 $L^\eta,L^1$ 两端以 Hölder 插值，$\theta=\eta/(1-\eta)$，得
$$
       \boxed{\qquad
           \frac{P^2}{q A}\le C (q/A)^\theta .
       \qquad}                                                      \tag{5}
$$
具体地 $\int h^{1/2}\,dv\le(\int h^\eta dv)^{1/(2-2\eta)}
(\int h\,dv)^{(1-2\eta)/(2-2\eta)}$。有固定宿主且 $g_R q\ge1$ 时第二行还给
$$
           g_R P^2/A\le C (g_R q^2/A)^\theta.                       \tag{6}
$$
这些结论都是同一张表的导数，不交换窗口与极限。
