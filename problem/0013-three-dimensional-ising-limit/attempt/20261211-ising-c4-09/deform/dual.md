# 磁荷平方的一次齐次读数与单阶择律

采用 t13s [远端磁泛函 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、t13w [多盒展开 (1)–(4)](../../20261211-scale-rigidity/response/addition.md) 和 t13v [同尺寸硬钉恢复 (1)–(6)](../../20261211-ising-kac-fold/extremal/capacity.md) 的候选输入。这一页与[单个非偶阶稿](../coefficient/power.md)的区别在于允许只读指数一的压强交互，不需要对单窗的全谱一次倒根和作收敛假设。

## 两种反向的平均序

给定归一磁切线 $X$，$Q_X(f)$ 为非负有界紧支窗的磁荷，记
$$
     \mathcal H_X(f)=\int_0^\infty Q_X(tf)^2\,\frac{dt}{t^2},
   \qquad
     \mathcal B_X(f,g)=\int_0^\infty Q_X(tf) Q_X(tg)\,\frac{dt}{t^2}.
$$
对固定支撑，$0\le Q_X(tf)\le\min\{t\int f,C\}$，由磁荷首项及 GHS。因而积分绝对收敛，$\mathcal H_X$ 在非负非零窗上严格正。对所有 $f,g\ge0$，
$$
  \boxed{\qquad
     \mathcal H_X(f)+\mathcal H_X(g)\le\mathcal H_X(f+g)
                \le\big(\sqrt{\mathcal H_X(f)}+
                                \sqrt{\mathcal H_X(g)}\big)^2 .
  \qquad}                                                           \tag{1}
$$
而且 $\mathcal H_X(cf)=c\mathcal H_X(f)$。场换单位时 $\mathcal H_{cX}=c^{-1}\mathcal H_X$。

上盖由 GHS 的次可加和三角不等式。下盖用 $Q_X$ 的联合凹性。确实由[实场模序 (1)](modulus.md)，沿任意非负坐标增加场，协方差矩阵按半正定序非增，等价于每站磁化作实场向量的函数在正锥联合凹。先取磁化的远端极限，再取磁窗极限，得到 $Q_X$ 同样凹。对 $z>0$ 定
$$
      F_z(f)=\left(\inf\{t>0:Q_X(tf)\ge z\}\right)^{-1}
$$
且约定空集给零。$F_z$ 一次齐次且超可加。若 $Q_X(f/a),Q_X(g/b)\ge z$，则 $Q_X((f+g)/(a+b))\ge z$，令 $a,b$ 分别趋向上确界。若一项为零，只用 $Q_X$ 保序。由
$$
                     \mathcal H_X(f)=\int_0^\infty 2z F_z(f)\,dz
$$
得下盖。证明在原格对 $Q$ 和任意单站磁化同样成立，有限支撑时用各自的有界性。

因此对概率平移平均，$\mathcal H$ 非减。[端点稿 (5)](markov.md)的一次齐次压强差 $E_1$ 对概率平移平均非增。以上都可先取有限个平移，若需紧支概率卷积，在固定紧盒内由有界窗的均方与指数矩传递。连续场上的 $E_1$ 在下节只用盒并版本。两份平均序各自没有常数损失，但不提供二者乘积的单调性。

## 只读一个积分阶数

令 $A,B$ 为有限个互不交轴平行半开盒的并，固定 $A_0=[0,1)^3$，$A_R=\{i:i/R\in A\}$。在原格按未定标的格站表取
$$
   \mathcal J(A_R,B_R)=
       \int_0^\infty \left[P(t\mathbf1_{A_R}+t\mathbf1_{B_R})
          -P(t\mathbf1_{A_R})-P(t\mathbf1_{B_R})\right]\frac{dt}{t^2}.
$$
$P(h)=\log E e^{\sigma(h)}$。仅使用两张站表不相交时的值。这时 $\mathcal J=E_1(\mathbf1_{A_R})+E_1(\mathbf1_{B_R})-E_1(\mathbf1_{A_R\cup B_R})$。被积括号由 FKG 非负。

沿任意磁切线列，取 $y_R=\lceil R^2\rceil e_1$，对每个给定 $A$ 有
$$
   \boxed{\quad
     \frac{\mathcal J(A_R,A_R+y_R)}
          {\mathcal J((A_0)_R,(A_0)_R+y_R)}
       \longrightarrow
           \frac{\mathcal H_X(\mathbf1_A)}
                {\mathcal H_X(\mathbf1_{A_0})}.
         \quad}                                                     \tag{2}
$$
因而以下三条等价。

* 题定 Comparator C。
* (2) 左边对每个有理盒并有全实宽度极限。
* 对每个有理盒并，$(u_R/R^3)E_1(\mathbf1_{A_R})$ 有全实宽度极限，其中 $u_R$ 为同一个固定非负非零光滑探针的方差一单位。

第二条只取同形远隔的两份源，且没有上游磁或热定标。第三条是[扣除体积项稿](surface.md)实轴积分的 $p=1$ 端点。该处两项各自的无穷远积分发散，应先相减。

## 远隔误差

把 (2) 的两份格窗同乘 $u_R/R^3$，则两份 $\mathcal J$ 也同比改变。对任意两个固定盒并，取各自的归一指数权
$$
    F_A(t)=e^{t U_R(A)}/E e^{tU_R(A)},\qquad
    U_R(A)=(u_R/R^3)\sum_{j\in A_R}\sigma_j .
$$
在分离距离 $D\gg R$，记 $k=D/R$，$y=D e_1$ 取格站。由多盒展开对任意固定 $t>0$ 有
$$
 \frac{\log E[F_A(t)\tau_y F_B(t)]}{u_R^2 G(y)}
      =\frac{\ell(F_A(t))}{u_R}\frac{\ell(F_B(t))}{u_R}
                                       +O_{A,B}(k^{-\eta})          \tag{3}
$$
对某个 $\eta>0$ 成立。$\ell$ 是真实磁泛函。误差对全部 $t$ 一致，因两份读数的一阶绝对矩均为一，多盒稿的 $P k^{-\eta}$ 余量除以 $u_R^2G(y)\asymp d^2$ 仍有幂余量，取对数的二次误差同理。在 $0<t\le1$ 改把 $F_A-1,F_B-1$ 代入多盒公式，因一阶绝对矩为 $O(t)$，(3) 的右侧与余项都可由 $C t^2$ 上盖。大段由 $C$ 上盖。因此
$$
     \frac{(u_R/R^3)\mathcal J(A_R,B_R+y)}{u_R^2G(y)}
                 \longrightarrow\mathcal B_X(\mathbf1_A,\mathbf1_B)
                                                                    \tag{4}
$$
只要 $D/R\to\infty$。这里先在每个固定强度用磁荷传递，再用两端的共同可积上盖。取 $A=B$ 得 (2)。

由[扣除体积项 (2)–(4)](surface.md)，因 $2/(3-\beta)<1<3/(3-\alpha)$，第三条的读数在指定切线列有极限
$$
   E_{1,X}(A)=\int_0^\infty
     \left[|A|\pi_X(t)-\log E e^{tX(\mathbf1_A)}\right]\,dt/t^2 .
$$
在切线上取同样的交互 $\mathcal J_X(A,B+y)$，由三份 $E_{1,X}$ 相加减得到。先在固定大整数 $k$ 处按 $D\simeq kR$ 传递 (3)，再送 $k\to\infty$，
$$
       \frac{\mathcal J_X(A,B+k e_1)}{K_X(k e_1)}
                   \longrightarrow\mathcal B_X(\mathbf1_A,\mathbf1_B).
                                                                    \tag{5}
$$
因此第三条也足以从同形的两份源恢复 (2) 右侧的比值，无需比较两枚切线的二点单位。

## 从平方读数到硬钉

若两枚归一磁切线 $X,Y$ 满足 $\mathcal H_Y=c\mathcal H_X$ 于全部有理盒并指标窗，则同式适用于任意有界非负紧支窗。先取 $0\le f\le1$，同[扣除体积项稿末节](surface.md)用细分的有理盒并逼近，保留共同支撑上界。二点和指数矩给每个固定 $t$ 的归一指数权在一阶绝对矩中逼近，磁泛函在共同盒内连续。$Q(tf)$ 的两端共同上盖允许积分，再用一次齐次性。

对任意给定的有界非负紧支 $f,g$，
$$
   \lim_{k\to\infty}
     [\mathcal H_X(f+\tau_{k e_1}g)-\mathcal H_X(f)-\mathcal H_X(g)]
                              =2\mathcal B_X(f,g).                  \tag{6}
$$
用多盒展开的磁荷相加及 GHS 的次可加，上盖和传递次序同前。故 $\mathcal B_Y=c\mathcal B_X$。最后固定 $\int g=1$，则
$$
       \boxed{\qquad
        \lim_{b\to\infty}\frac{\mathcal B_X(bf,g)}{\log b}
                     =Q_X^\infty(f):=\lim_{t\to\infty}Q_X(tf).
       \qquad}                                                      \tag{7}
$$
确实 $t<1/b$ 用两端线性上盖积分为 $O(1)$，$t>1$ 用两端有界性同样。中间取 $t=b^{-s}$，除以 $\log b$ 后为 $0<s<1$ 上 $Q_X(b^{1-s}f)\,Q_X(b^{-s}g)/b^{-s}$ 的积分。被积项一致有界且逐点趋于 $Q_X^\infty(f)$。

由 (7)，任意等大有理立方的有限分离图样上，全正硬钉磁荷满足同一个比例。按 t13v 同尺寸硬钉恢复，$X,Y$ 的律只差正常数。同一探针方差一使两律相同。结合[紧性、混合矩与换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，得到两项条件均蕴涵 C。反向由 (2) 和第三条的切线传递直接给出。本稿未证明任何一项跨格距的收敛。
