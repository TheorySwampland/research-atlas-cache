# 压力投影余量对应的第二枚零长度点源

Lacia，ising-max-10。固定[题定模型](../ATTEMPT.md)的一枚实际切线 $X$。采用[共同导数 (1)–(3)](common.md)、[压力投影 (1)–(3)、(5) 及 (6) 后的识别](leak.md)、[径向投影](quotient.md)、[磁标定](tracebound.md)、t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)和相应候选上游。下文用同一切线上的压力投影下确界 $d(z)=0$，参数 $z>0$ 只取一次。实际上只用由它得到的局部条件，即压力投影稿 (1)。不要求初值逼近列有任何共同的普通范数上盖。

## 结论

写 $U=U_z$，$r=\Lambda$，$M$ 为质量，$S$ 为静止自旋，$\mathcal V=\operatorname{Dom}M$，$\Phi=I1$，$\tau(v)=\langle\Phi,v\rangle$，内积右线性。令 $m_y=\tau(U_y)$，于是 $m_{L^2}=n_X(L)/L^2\asymp h_X(L)^2/L^2$，$h_X(L)^2=K_X(1/L)/L$。取
$$
   p=|U|_r^2,\qquad E=E(0),\qquad \alpha=m_z-E\ge0
$$
按压力投影稿的定义，其中 $E>0$。对于每个 $v\in\mathcal V$，设 $a_v=\langle U,v\rangle_r/p$。下文证明其在零端有连续代表。记 $A(v)=a_v(0)$。则
$$
 \boxed{\begin{aligned}
    \langle s,v\rangle&=\tau(v)-E A(v)
                   =\mathfrak r(U,v),\qquad s\in\mathcal V^*,\\
    \|M^{-1}s\|^2&=\alpha,\\
    \|\mathbf1_{M\le L}s\|&\le C_{X,z}\min\{h_X(L),\ L^2/h_X(L)\}
                            \qquad(0<L<\infty).
 \end{aligned}}                                                     \tag{1}
$$
这里 $\mathfrak r$ 为质量型减共同导数型。$s$ 是点源，即消去长度支在开正轴紧带内的型域向量。它在 $\mathcal G$ 上为零。若采用[环带 (3)](annulus.md)的 $h$，则 $M^{-1}s=-E h$。若 $s=0$，由压力投影稿 (6) 后的约化与重建，$X$ 整场尺度固定。特别，非固定的例外必给出一枚非零新点源，它在低质量端比磁点多消失一份严格幂次。

再用 06 [短长度真交 (1)](../../20261211-c4-06-exterior-response/disk/short.md)和 02 [点源的传播](../../20261211-ising-c4-02-entropy/front/source.md#定自旋的反局域性)，则
$$
  \boxed{\quad
     \mathbf1_{|S|\le j}s=s\quad\text{对某个有限 }j
                   \quad\Longrightarrow\quad s=0 .
      \quad}                                                        \tag{2}
$$
(2) 只在额外点源上要求有限自旋。无需在整份长度扩张上设自旋零。现有的 [07 归一列逃逸](../../20261211-ising-c4-07-radial-comparison/commutator/low.md)针对发散的普通范数，未给出 (2) 所需的源上截断。下面另给允许近似的量词。

## 尚有边界项时的普通径向投影

令 $P$ 为到 $\mathcal H_U=\overline{\{f(\Lambda)U:f\text{ 有界 Borel}\}}$ 的普通正交投影。此处的 $P$ 不同于共同导数稿中到所有初值生成空间的投影。令 $R$ 为 $E(r)>0$ 的右端，允许无穷。记 $j_v=\langle U,\mathcal D v\rangle_r/p$。由压力投影稿 (1)–(2)，
$$
      \mathcal D U=-E(r) U/p,\qquad
      E'=-E(r)^2/p-zp,\qquad
           p,\ p^{-1}\in L^1([0,l])\quad(l<R).
$$
只用支在开正轴的光滑紧窗来测 $\mathcal E_z(U,\chi v)$。由于在 $U$ 的槽上只需 $\chi=1$ 于测试的支撑邻域的紧带截断，$\mathfrak r(U,\chi v)=0$。具体可先将 $U$ 换成与 $\chi$ 支撑间隔外才有改变的内紧截断，按 t16y [同槽 (1) 后](../../20261211-scale-rigidity/lacunary/ims.md)的型局部性和共同导数的乘法公式，配对不变。于是[径向投影 (2)–(3)](quotient.md)的推导在开轴仍给
$$
       (E(r)a_v)'=E(r)j_v-zp a_v,\qquad
       a_v'=j_v+(E(r)/p)a_v\quad(0<r<R).                            \tag{3}
$$
第一式在整个开轴按零延拓读。$E(r)a_v$ 的导数可积，故它在零有极限，在右端为零。除以 $E(r)$ 得 $A(v)$，且 $A$ 在 $\mathcal V$ 上有界，可直接用 $\int(|E(r)j_v|+zp|a_v|)dr\le C\|v\|_{\mathcal V}$。把测试换为 $v$ 本身，由 (3) 得
$$
    \langle\mathcal D U,\mathcal D v\rangle+z\langle U,v\rangle
         =\int_0^R[-E(r)j_v+zp a_v]dr=E A(v).
$$
这给 (1) 的第一式。$A(U)=1$，所以 $\mathfrak r(U,U)=\alpha$。

任意有界光滑 $f$，导数紧支于 $(0,R)$，有
$$
   \mathfrak r(fU,v)=\overline{f(0)}\,\mathfrak r(U,v),\qquad
   \mathcal E_z(fU,v)=\overline{f(0)}\,\tau(v)
                 +\int_0^R\overline{f'}a_v' p\,dr .
                                                                    \tag{4}
$$
首式因 $(f-f(0))U$ 在 $\mathcal G$，大端截断可由压力投影稿 (5) 的图等式去掉。次式用 (3) 分部，$E(r)a_v$ 的右端值为零。取 $f(0)=0$，用 $\mathcal E_z(fU,fU)=\int|f'|^2p$、对导数取上确界得到 $\int|a_v'|^2p\le\mathcal E_z(v,v)$。按零端值与导数的二次范数逼近 $a_v$，用 $p^{-1}$ 局部可积确定普通极限，由 (4) 得
$$
 \boxed{\quad
      Pv=a_v U\in\mathcal V,\qquad
      \mathcal D(Pv)=j_v U=P\mathcal D v,\qquad
      \mathfrak r(Pv,\cdot)=\overline{A(v)}\,\mathfrak r(U,\cdot).
      \quad}                                                        \tag{5}
$$
特别
$\|M Pv\|^2\le\|Mv\|^2+\alpha |A(v)|^2$。此处没有令 $P$ 约化质量。

## 闭空间中的正交分量

记 $B$ 为普通空间中到 $\overline{M\mathcal G}$ 的正交投影。从 $M g\mapsto\mathcal Dg$ 在 $\mathcal G$ 上等距且 $\mathcal D\mathcal G$ 在 $\mathcal K$ 稠密，按共同导数稿 (1)，对任意 $v,w\in\mathcal V$ 有
$$
   \langle BMv,BMw\rangle=\langle\mathcal D v,\mathcal D w\rangle,
   \qquad
   \mathfrak r(v,w)=\langle(1-B)Mv,(1-B)Mw\rangle .
$$
所以 $k=(1-B)MU$ 满足 $s=Mk$ 于型反对偶中，$\|k\|^2=\alpha$。无零质量给 (1) 中逆质量的断言。又由 (5)
$$
                   (1-B)M Pv=A(v)k .                                \tag{6}
$$
对于环带稿的 $w_i=\chi(C_i-aU)$，其 $a(0)=1/E$。由 (5)，$(1-B)M w_i=-k/E$ 恒成立，$BMw_i\to0$，故 $h=-k/E$。

## 两端的质量估计

在高端用 $\tau(Pv)=m_z A(v)$ 和 (5)，对一切 $y>0$ 有
$$
    m_z |A(v)|\le\sqrt{m_y}\,
       \big(\mathcal E_y(v,v)^{1/2}+\sqrt\alpha |A(v)|\big).
$$
$m_y\to0$ 当 $y\to\infty$。故对充分大 $y$ 有
$\|(M^2+y)^{-1/2}s\|\le C\sqrt{m_y}$，这里使用 (1) 首式和 $\|\tau\|_{\mathcal E_y^*}=\sqrt{m_y}$。取 $y=L^2$，得高端上盖。

低端的反向很重要。$m_y\to\infty$ 当 $y\downarrow0$，对 $v=U_y$ 有
$$
     |E A(U_y)-m_y|=|\langle k,MU_y\rangle|
                          \le\sqrt{\alpha m_y},
     \qquad A(U_y)\sim m_y/E .
$$
对充分小 $y>0$ 令
$$
             q_y=(P-1)U_y/A(U_y) .
$$
由 (5)–(6) 得
$$
 \boxed{\qquad
     \|M q_y-k\|+\sqrt y\|q_y\|
                     \le C/\sqrt{m_y}.
           \qquad}                                                  \tag{7}
$$
的确，$M P U_y-A(U_y)k=BM P U_y$ 的范数至多 $\|MU_y\|$。因而对 $L=\sqrt y$，
$$
      \|\mathbf1_{M\le L} k\|
         \le\|M q_y-k\|+L\|q_y\|\le C/\sqrt{m_y}.
$$
再乘 $L$ 得低端 $L^2/h_X(L)$。紧段内增大常数即可。这里 $q_y$ 只在齐次质量型中逼近 $k$，未声称其普通收敛。

## 真实交空间足够

取实偶 Schwartz $\varphi$，$\varphi(0)=1$，Fourier 支撑在 $[-1,1]$。由余弦有限传播及点源支撑，$s_l=\varphi(lM)s$ 为长度至多 $l$ 的普通向量，对 $0<l<1$ 有
$$
                \|s_l\|\le C h_X(1/l)
$$
（在 $1/l$ 以上的质量二幂带用 (1) 及严格滑动上幂求和）。若 (2) 左侧成立，$s_l$ 还在 $|S|\le j$，可增大 $j$ 至少为二。故 06 短长度真交 (1) 给某个 $c_l$ 及 $\eta>0$，在所有 $R\ge l$ 有
$$
   \|\mathbf1_{M\le1/R}(s_l-c_l\Phi)\|
                 \le C_j (l/R)^\eta h_X(1/R).
$$
因 $\|\mathbf1_{M\le t}\Phi\|\asymp h_X(t)$ 且 (1) 的低端为 $o(h_X(t))$，固定 $l$ 令 $R\to\infty$ 得 $c_l=0$。反过来固定 $R$ 令 $l\downarrow0$，得 $s=0$。磁质量累计的下盖可由标定的 Laplace 积分在 $C t$ 截断、统一滑动幂再作定倍换元得到。

更一般地，只要有 $l_i\downarrow0$、$j_i\ge2$、$v_i\in\mathcal U_{l_i,j_i}$（06 稿中的真实交空间），满足
$$
 \begin{gathered}
       \mathbf1_{M\le L}v_i\longrightarrow\mathbf1_{M\le L}s
                      \quad\text{对每个固定 }L<\infty,\\
       C_{j_i}l_i^\eta\|v_i\|/h_X(1/l_i)\longrightarrow0,
 \end{gathered}                                                      \tag{8}
$$
也有 $s=0$。这里 $C_j,\eta$ 必须是同一真交估计的常数与共同余幂。由该估计，在一枚固定且磁质量非零的谱带上迫使磁系数收敛，所有低带得到同一倍数的 $\Phi$，再由 (1) 低端消去该倍数。此说法不依赖在 $i$ 上一致的低端小量。一般点源仅靠先截长度再截自旋并不给 (8)。

## 范围和版本

本稿给单个压力零点的必要障碍，并将排除条件缩到一枚特定点源的自旋上。尚未从原格证明 (8) 或给出压力零点，也未证明完整 C。在逐切线都有这样的零点且均排除例外时，才可沿入口所引 07 选择及原格量词归约到同一极限律上的全部格距、全部混合矩及非零弱子列只差正常数。

所引本端共同导数、径向投影、压力投影、环带与磁标定的 Git blob 分别为 `c95145024660`、`72660340e031`、`0a17c42c3961`、`fe06a09d1144`、`56d2a4fa6d5d`。06 短长度真交、02 点源、t16w 磁质量、t16y 取等选择依次为 `78a1551cde6d`、`29f0cefb585b`、`5064b92927dc`、`2a7f4a9f8f88`。所有正文按各自所列上游候选前提使用。
