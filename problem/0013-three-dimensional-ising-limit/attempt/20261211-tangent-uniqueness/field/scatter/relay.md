# 远端磁标的全谱相对逼近

本页采用 01 端[两标正实部 (1)–(3)][oscillation]、[完整环带 (3)][corridor]、[偶部二次上盖 (1)][merge]及[原格磁荷传递 (2)–(3)][charge]的候选前提。固定题定三维临界零场无限自由态。实磁荷记为 $Q$，一枚非负线性磁标 $m$ 在源 $z$ 上的磁化记 $m(z)$，不同处另标场律。下文给出一个在全剂量和全排名上一致的结论。

## 结论

先用原格单位，源支在 $Q_r(0)$，$r\ge1$，$|y|_\infty\ge R\ge C_*r$。令 $U$ 为无穷远磁标，$V$ 为 $\sigma_y/G(0,y)$，于是 $m_U=Q$。在实际磁切线 $X$ 上亦可用同式，$r>0$，此时 $V$ 可取
$$
      V=\frac{X(\rho)}{\int K_X(0,y)\rho(y)\,dy}
$$
其中 $\rho$ 为非负光滑紧支概率窗，支在 $Q_R(0)$ 之外。也允许在离源正距的区域以单点插入理解 $V$。设 $\delta=(r/R)^\eta$，$\eta>0$ 仅依模型，可按需缩小。任取非零非负光滑紧支体窗 $f$，记
$$
    m_i(z f)=\sum_k a_{i,k}\frac{z}{1+z^2/\alpha_k^2},
                     \qquad i=U,V ,
$$
$\alpha_k$ 为 $f$ 的正虚根高度。原格只用有限非负站表。则有
$$
 \boxed{\quad
       \sum_k\frac{s}{1+s^2/\alpha_k^2}
                  \frac{(a_{U,k}-a_{V,k})^2}{a_{U,k}+a_{V,k}}
                       \le C\delta\,Q(sf)
                       \qquad(0<s<\infty).
       \quad}                                                        \tag{1}
$$
两权都为零时该项取零。特别当 $s\downarrow0$ 时，除 $s$ 后给全部磁权的平方 Hellinger 距离至多 $C\delta\int f$。高剂量仍按相应的实际磁荷计费。常数与窗的形状、幅度和两者的比值无关。该估计没有为质量极小的单枚根给相对误差。

对任意复源 $z$，支撑仍在同一盒内，各点 $|\arg z_j|\le\theta<\pi/2$，零坐标允许，记 $a=|z|$。有
$$
 \boxed{\quad
         |m_U(z)-m_V(z)|\le C(\cos\theta)^{-1}
                                  \sqrt\delta\, Q(a).
       \quad}                                                        \tag{2}
$$
实际切线上只需有限非负窗的复组合，其逐点值满足上述角条件，测度版本不在本页使用。

## 两标的矩阵

先在有限正键连通零场图上取两个非零非负自旋线性组合 $U,V$，写
$$
 \begin{gathered}
       m=m_U+m_V,\quad d=m_U-m_V,\quad
       G_{UV}=E_0(UV),\qquad C_{UV}(z)=E_z(UV)-m_U(z)m_V(z),\\
       F(z)=\frac{d^2/4+E_z(UV)-G_{UV}}m
                  =\frac m4+\frac{C_{UV}(z)-G_{UV}}m,\qquad
       \mathcal B(z)=
       \begin{pmatrix}m&d\\d&4F\end{pmatrix}.
 \end{gathered}
$$
则
$$
            \boxed{\qquad \Re\mathcal B(z)\succeq0
                              \quad(\Re z_j>0).\qquad}              \tag{3}
$$
这里实部按伴随定义。按[两标振荡稿 (1)][oscillation]的同一证明，取 $z=s u+i w$，$u$ 逐项正且有理，$w$ 为任意固定实表。沿此线各项为某个 $e^{2s/N}$ 的有理函数。右、左半面无极点。虚轴上配分的简单根处设 $m_U,m_V$ 的留数为 $p,q$，均正。由 $F$ 第一式，$\mathcal B$ 的留数矩阵为
$$
           \begin{pmatrix}
                p+q&p-q\\ p-q&(p-q)^2/(p+q)
           \end{pmatrix}\succeq0 .
$$
若配分非零但 $m=0$，则 $m'$ 严格正，且 $C_{UV}-G_{UV}\ge0$，由[任意虚部下 (7)][minimum]对非负权求和。此时只有右下项可能留正的简单极点。一个周期的全部留数分别乘相应的 $\coth$ 核后相加，减去此和所得有理函数无极点，且在实无穷两端有界，故为常矩阵，在虚轴的正规点实部为零。这给 (3)，再按连续性放宽 $u$。若只有非负实部，在分母非零处可取极限。本证明同时说明任意非负线性标均可使用。

对任意非零实源 $a\ge0$，$\mathcal B(a)$ 为实对称正半定矩阵。把每个非零坐标的右半面以 $a_j$ 映到圆盘中心，记 $q=\sup_j|(z_j-a_j)/(z_j+a_j)|$，零坐标同时略去。对任意实列 $v$，标量正实部函数 $v^\top\mathcal B v$ 在新中心为实，沿连接给定点的解析圆盘作 Schwarz 估计，可得
$$
        |v^\top\mathcal B(z)v|
               \le\frac{1+q}{1-q}\,v^\top\mathcal B(a)v .
$$
中心为零时函数恒零。对 $v=(t,\pm t^{-1})$ 极化，优化 $t>0$ 得
$$
              |d(z)|\le\frac{1+q}{1-q}\sqrt{4m(a)F(a)} .             \tag{4}
$$
特别 $a=|z|$ 时比值至多 $2/\cos\theta$。

## 实轴上的任意剂量

现在转入无限原格。先取远处站 $\sigma_x/G(0,x)$ 逼近 $U$，$V=\sigma_y/G(0,y)$ 如前。固定源、$y$ 后先送自由盒到无穷，再送 $|x|\to\infty$。$\mathcal B$ 中同时涉及两标的差趋于
$$
        E_a(UV)-G_{UV}
              =\frac{\ell(\sigma_y V_a)}{G(0,y)},\qquad
        V_a=\frac{\cosh(\sigma(a))}{E e^{\sigma(a)}}-1 .
$$
实轴上该式非负由 GKS，奇部配对为零。取 $l=|y|_\infty$，$g_l=\sqrt{G(0,le_1)}$。把 $V_a$ 投到半宽 $l/5$ 的原点格面，$\sigma_y$ 投到另一张以 $y$ 为心的同宽格面。按[偶部上盖 (1)][merge]与正臂，两个投影的上确界至多
$$
              C (Q(a)g_l)^2(r/l)^\eta,\qquad C g_l .
$$
这些替换在 $\ell$ 中精确，因为可先与位于两面外部的远站配对。整个读数支在半宽 $O(l)$ 的盒内，$\ell$ 的一次范数上盖为 $C/g_l$。再用 $G(0,y)\asymp g_l^2$ 得
$$
     0\le E_a(UV)-G_{UV}\le C\delta Q(a)^2,\qquad
                m_V(a)=Q(a)(1+O(\delta)).                         \tag{5}
$$
第二式由将 $a$ 连到一枚鬼点及[完整环带 (3)][corridor]。所以 $m(a)\asymp Q(a)$，$0\le4F(a)\le C\delta Q(a)$，代 (4) 得 (2)。注意 $r$ 只限制源的支撑，没有对实场强度作截断。

沿射线使用 (3) 的矩阵正实部表示。每枚根处右下项的留数是前述 $\Delta(p,q)=(p-q)^2/(p+q)$。在 $s>0$ 对正负根成对求和，仅留配分根，其余非负贡献丢去。因 $p=a_{U,k}\alpha_k^2/2,\ q=a_{V,k}\alpha_k^2/2$，所留恰是 (1) 左侧，上盖 $4F(sf)$ 即给 (1)。也可先在有限标、有限图上对表示测度用矩阵正性，再作极限，这样不需要先在原格约定重根处的标。详细办法见下一节。

## 传递与反向转动

对任意有限图、固定正实剂量 $s$，亦可在
$$
                   z=s(wg+w^{-1} f),\quad \Re w>0
$$
使用 (3)，$f,g$ 为非负窗，合支撑在 $Q_r$。对 $m_U,m_V$ 分别记对应[反向谱构造][split]中的 $[0,\infty]$ 上表示测度为 $\nu_{U,s},\nu_{V,s}$。对 $4F$ 的测度记为 $\xi_s$。对实列逐一使用标量表示，由唯一性和极化，矩阵测度
$$
       \begin{pmatrix}
        \nu_{U,s}+\nu_{V,s}&\nu_{U,s}-\nu_{V,s}\\
        \nu_{U,s}-\nu_{V,s}&\xi_s
       \end{pmatrix}
               \quad\text{为正}.
$$
所以
$$
      \int\frac{(d\nu_{U,s}-d\nu_{V,s})^2}
                      {d\nu_{U,s}+d\nu_{V,s}}
                   \le \xi_s([0,\infty])=4F(s(f+g)).                \tag{6}
$$
分式按共同支配密度理解。正测度表示的传递只用实轴各点收敛及在一处的共同上盖，见[反向谱构造][split]。有限图先自由耗尽，再送远端，最后按格胞逼近传给切线。对无穷远标与有限标差异的上盖只须在送远端后用 (5)。若右下项仅有总质量上盖，可取测度弱聚点，仍保留矩阵正性。普通射线上用 $z=s w f$ 同理得 (1)，包括原格可能有可消点时，只计正核表示中可见的原子。有限探针的线性组合可在格上对 $\sigma_y/G(0,y)$ 作凸混合，由二次分式的共同凸性或直接再用 (3)。场单位改变时各矩阵项都乘相同的正倍数。切线上的单点探针用邻近光滑概率窗趋向相应位置，逐个根处使用[分离插入][satellite]的连续性，最后取非负和的下极限。

综上，(6) 不等式右端可在极限后换成 $C\delta Q(s(f+g))$。它在每个剂量上成立。将 $\nu$ 乘 $2u(1+u)$ 再按 $ds/s^2$ 积分得到的反向谱还要注意低端。下面给一个允许依赖方差的版本。令 $I=\int(f+g)$，$V_0=E[X(f+g)^2]$，$B_0$ 是 $\sup_{t>0}Q(t(f+g))$ 的任意有限上盖。设 $\bar\rho_i=(1+u)^{-3}\rho_i$。则
$$
      \boxed{\quad
      H^2(\bar\rho_U,\bar\rho_V)\le
         C\delta I\left(1+\log^+\frac{B_0\sqrt{V_0}}{I\delta}\right).
           \quad}                                                     \tag{7}
$$
取 $0<\delta\le1/2$。在 $s\ge s_0=\delta/\sqrt{V_0}$ 上用 (6)，因 $2u/(1+u)^2\le1$，费用至多 $C\delta\int_{s_0}^\infty\min(s I,B_0)\,ds/s^2$。在低端 $s<s_0$，表示测度在开区间只能来自配分零点。沿 $w=i\sqrt u$ 对有号窗用各阶二点绝对值上盖，有根必须有
$$
                 2\le s^2 E[X(\sqrt u\,g-u^{-1/2}f)^2]
                        \le s^2 V_0\max(u,u^{-1}).
$$
首步是 $\cos x\ge1-x^2/2$。于是根处 $2u/(1+u)^2\le s^2 V_0$，两个端点权为零。只用两标总质量和至多 $C s I$，低端费用即至多 $C\delta^2 I$。两段用平方 Hellinger 距离的正和不等式及推前收缩，见[全谱距离稿][affinity]。这就得到 (7)。未从逐个剂量的 (6) 直接对低端作发散的对数积分。

[oscillation]: ../../../20261211-c4-01-dilation-order/walk/oscillation.md
[minimum]: ../../../20261211-ising-c4-09/deform/modulus.md
[corridor]: ../../higher/corridor.md
[merge]: ../../defect/merge.md
[charge]: ../../transport/charge.md
[split]: ../sector/split.md
[satellite]: ../sector/satellite.md
[affinity]: affinity.md

## 用实荷缺口代替方差

在 (7) 的条件下记 $p=f+g$，对任意 $s_0>0$ 有
$$
    \boxed{\quad
        H^2(\bar\rho_U,\bar\rho_V)
         \le C\left[I-\frac{Q(s_0 p)}{s_0}
                  +\delta I\left(1+\log^+\frac{B_0}{I s_0}\right)\right].
       \quad}                                                        \tag{8}
$$
此处只要实轴读数存在并有固定盒上盖。因而即使 $p$ 所看方差很大，实轴在弱剂量上接近线性也足够。

高端同 (7)。在 $0<s\le s_0$ 上，令 $m_i(s)=m_i(sp)$，$I_i=m_i'(0)$，$i=U,V$。用[反向转动 (4)](../sector/curve.md)和 GHS 的逐项符号，
$$
       \int\frac{2u}{(1+u)^2}\,d\nu_{i,s}(u)
              \le\frac14[m_i(s)-s m_i'(s)-s^2 m_i''(s)] .
$$
两标都适用，因为正标磁化的二阶源导数非正，远标按实轴极限传递。右侧按 $ds/s^2$ 积到 $s_0$，给
$$
               \tfrac14[I_i-m_i(s_0)/s_0+I_i-m_i'(s_0)]
                       \le I_i-m_i(s_0)/s_0 .
$$
最后对每项 $s/(1+c s^2)$ 直接用 $1-(1-x)/(1+x)^2\le3x/(1+x)$，$x=c s_0^2$。由 (5)，$I_V=(1+O(\delta))I$ 且 $m_V(s_0)=(1+O(\delta))Q(s_0 p)$。把两个低端总质量相加即得 (8)。

特别取 $p=p_0+h$，$p_0$ 是固定非零光滑紧支非负窗，$h\ge0$ 支在共同固定盒内，$\int h\le1$。实轴单调给
$$
            I-\frac{Q(s_0 p)}{s_0}
                  \le\int h+\int p_0-\frac{Q(s_0p_0)}{s_0}
                  \le\int h+C_{p_0}s_0^2,\qquad s_0\le1 .
$$
用 $s_0=\sqrt\delta$，得到
$$
       H^2(\bar\rho_U,\bar\rho_V)
                \le C_{p_0,r}\big(\int h+\delta\log(e/\delta)\big).   \tag{9}
$$
分成 $f,g$ 两组的方法任意，不用控制 $h$ 的方差、根数、微观支撑的数目或宽度。这个结论也适用于[预置剂量表](grid.md)所用的集中窗族。它控制的是换标的代价，没有比较两张不同的格宽。
