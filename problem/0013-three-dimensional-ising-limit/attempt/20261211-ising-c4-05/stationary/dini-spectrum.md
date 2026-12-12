# 临界分离树上的首根余量和高阶磁谱

**ising-05，Lacia，条件证明。** 只讨论[平方和反例 (2)–(6)](dini.md)所构造的窗列及其原假设。另用[正分式](../../20261211-conformal-locality/choice/magnetic/odd.md)和[反解 (6)–(9)](calibrate.md)。所有比较常数可依赖固定树的网比、窗形和 $t_0$，不依赖截断深度 $k$、谱位置或矩阶。

## 结论

记 $A=A_k=1+\sum_{j<k}\omega_{j\ell}^2\to\infty$，$v=v_k(t_0)$，有 $J_X(v)=t_0$、$|v|\asymp A^{-1/2}$。以 $\lambda$ 表首根及以下各正根的倒数，用总质量归一的**磁荷谱** $\pi$，把谱位置写成 $x=1-\lambda^2$，
$$
       \frac{J_X(sv)}{|v|}
             =\int_{[0,1]}\frac{s}{1-(1-x)s^2}\,d\pi(x),
                 \qquad \pi([0,1])=1 .
$$
该谱是单腿磁荷的谱，不是根的等权计数。则
$$
 \boxed{\begin{aligned}
      1-F_X(v)&\asymp A^{-1}\asymp |v|^2,\\
      \frac{J_X(sv)}{|v|}&\asymp
                       \frac{s}{\sqrt{1-s+A^{-1}}}\quad(0<s\le1),\\
       \pi([0,x])&\asymp\sqrt x
                            \qquad(C_0/A\le x\le1).
 \end{aligned}}                                                     \tag{1}
$$
$C_0$ 是充分大的固定常数。$x<c_0/A$ 时无质量，对更靠近端点的第一枚原子未给单独下盖。记 $P_{2m+1,X}(v)=[s^{2m+1}]J_X(sv)$，则
$$
 \boxed{\begin{aligned}
       &P_{2m+1,X}(v)/|v|\asymp (m+1)^{-1/2}
                                                &&(0\le m\le A),\\
       &c A^{-1/2}e^{-C m/A}\le P_{2m+1,X}(v)/|v|
                          \le C A^{-1/2}e^{-c m/A}
                                                &&(m\ge A).
 \end{aligned}}                                                     \tag{2}
$$
以下只需 $k$ 足够大。没有把这种单场构造推成任意两场的最佳比序列。

## 从反解的一次导数得到精确的伸缩量级

令 $x_C(z)$ 表将儿子以同一磁荷参数 $z$ 合并后，父磁荷除以父质量 $m_C$ 的结果。由[反解展开 (6)](calibrate.md)，在小正段
$$
       x_C(z)=z+c_C z^3+O(d_C z^5),\qquad
       x'_C(z)=1+3c_C z^2+O(d_C z^4),
                    \qquad c_C\asymp d_C .
$$
取 $w=x_C(z)$，则 $z=\phi_C(w)$。比较对数导数和长度平方比，三次主项正好抵消，
$$
       \frac{w\phi'_C(w)}{\phi_C(w)}
          =\frac{x_C(z)}{z x'_C(z)}
          =\left(\frac{z}{w}\right)^2(1+O(d_C w^4)).
                                                                    \tag{3}
$$
确实将左商再除以 $(z/w)^2$，得到 $(x_C(z)/z)^3/x'_C(z)$，分子和分母的二次项同为 $3c_C z^2$。这比每次只付一个固定比例的折扣更精确。

根输入 $0<t\le 2t_0$，沿通向末盒 $D$ 的路径 $C_0,\ldots,C_k=D$，写 $t_j=t_{C_j}(t)$。由[反解 (9)](calibrate.md)，
$$
           t_{j+1}^{-2}-t_j^{-2}\asymp d_{C_j},\qquad
           t_j^2-t_{j+1}^2\asymp d_{C_j} t_j^4 .
$$
第二式用 $t_{j+1}/t_j$ 的固定正下盖。于是 (3) 中乘性误差的对数绝对值之和至多 $C t^2$。末盒反解 $s_D$ 的对数导数是 $1+O(b_D^2t_k^2)$，亦可计入此误差。记 $\lambda_D(t)=s_D(t_k)$ 为末盒的**剂量系数**，这里下标 $D$ 区别于谱变量 $\lambda$。得
$$
 \boxed{\qquad
       \frac{d\log\lambda_D(t)}{d\log t}
           =(t_k/t)^2\exp(O(t^2))
                      \asymp\frac1{1+A t^2}.
 \qquad}                                                            \tag{4}
$$
因为 $t_k^{-2}-t^{-2}\asymp A-1$。这对所有 $D$ 共同成立，无须相同几何下各路径的三次常数一致。

## 首根余量的两个方向

从 $t_0$ 到 $2t_0$ 积分 (4)，各末盒的剂量比均至少 $1+c/A$。校准路径在 $2t_0$ 时仍在首根前，参见[反例 (4)](dini.md)。由首根倒数对正窗的单调性和一次齐次性，
$$
       (1+c/A) F_X(v)\le F_X(v_k(2t_0))<1 .
$$
这给 $1-F_X(v)$ 的**下盖**，没有用正分式反推该方向。

在 $t_0$ 处 (4) 给逐点
$$
       (c/A)v\le t_0 v_k'(t_0)\le(C/A)v.
$$
由于 $J_X(v_k(t))=t$，正方向导数非负，链式法则给
$$
                    \frac{DJ_X(v)[v]}{J_X(v)}\asymp A .
$$
而正分式逐项比较给左边至多 $(1+F_X(v)^2)/(1-F_X(v)^2)$，所以 $1-F_X(v)\le C/A$。这证明 (1) 首行。

## 整条径向读数

对 $0<t\le t_0$，积分 (4) 得
$$
  c I(t)\le\log\frac{\lambda_D(t_0)}{\lambda_D(t)}\le C I(t),
             \qquad
     I(t)=\int_t^{t_0}\frac{dr}{r(1+A r^2)}
          =\tfrac12\log\frac{t^{-2}+A}{t_0^{-2}+A}.
$$
对 $1/2\le s\le1$，分别取 $I(t_-)=-\log(s)/c$ 和 $I(t_+)=-\log(s)/C$，得
$$
            v_k(t_-)\le s v\le v_k(t_+),\qquad
                      t_-\le J_X(sv)\le t_+ .
$$
两端都与 $(1+A(1-s))^{-1/2}$ 可比，因固定 $\gamma>0$ 时 $s^{-\gamma}-1\asymp1-s$ 在这段成立。用 $|v|\asymp A^{-1/2}$。对 $0<s\le1/2$，直接用正分式给 $s\le J_X(sv)/|v|\le4s/3$。得 (1) 第二行。

## 磁谱端点

置 $s=(1+u)^{-1/2}$，于是
$$
       L(u)=\int\frac{u}{u+x}\,d\pi(x)
          =\frac{u s J_X(sv)}{|v|}
          \asymp u/\sqrt{u+A^{-1}}\qquad(0<u\le1).
$$
故 $\pi([0,x])\le 2L(x)\le C\sqrt x$，上盖对 $0<x\le1$ 都成立。又由首根余量，谱在 $x<c_0/A$ 空缺。对任意 $K>1$，按 $K u$ 起的二幂层分解，
$$
       \int_{x>K u}\frac{u}{u+x}\,d\pi(x)
          \le \sum_{j\ge0}\frac{C\sqrt{2^{j+1}K u}}{2^jK}
          \le C'\sqrt{u/K}.
$$
在 $A^{-1}\le u\le1$ 有 $L(u)\ge c'\sqrt u$，取固定 $K$ 充分大，得到 $\pi([0,K u])\ge c''\sqrt u$。这给 (1) 末行，可取 $C_0=K$。

最后
$$
                 P_{2m+1,X}(v)/|v|=\int(1-x)^m d\pi(x).
$$
对 $m\ge1$，用 $\pi([0,x])\le C\sqrt x$ 和 $(1-x)^m\le e^{-mx}$ 分层得上盖 $C/\sqrt m$。若 $m\le A/C_0$ 且 $m\ge2$，只取 $x\le1/m$ 得匹配下盖。若 $m\ge A/C_0$，只取 $x\le C_0/A$ 得下盖 $c A^{-1/2} e^{-C m/A}$，用 $A\ge 2C_0$。若 $m\ge A$，一半指数用 $x\ge c_0/A$ 给 $e^{-c_0m/(2A)}$，余下一半用已得上盖。这给 (2)，$m=0,1$ 可由质量为一和单调性补齐。

本构造表明在单场上，首根接近一、总质量趋零和端点谱质量在归一后趋零这三件事相容。它不否定另加跨场接触或大侧余量后能得到更强的上盖。
