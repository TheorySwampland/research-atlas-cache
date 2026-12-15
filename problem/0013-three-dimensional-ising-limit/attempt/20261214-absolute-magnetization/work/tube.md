# 两个不同的极限在一格读数上必有相反的次序

取[零场三阶稿](third.md)的记号。$z$ 为第一坐标，$u$ 为横向两坐标。$\mathcal U$ 是所有非零非负光滑紧支窗，在每一根竖线上关于零对称且沿正半轴非增。令 $X,Y$ 为题定同一无限格在不同格距列上所得的两个非零场极限，各自的正常数单位任选。置
$$
       j_X(f)=\frac{E|X(f)|X(\partial_z f)^2}{E|X(f)|^3}.
$$
除[三阶稿](third.md)的基本输入外，采用[滑动红外与镜面比较](../../20261211-critical-magnetic-path/paper/scale.tex)中 $\chi_N/\chi_r\lesssim(N/r)^2$ 和 $G(x)\asymp\chi_{|x|_\infty}/|x|_\infty^3$。不要求严格的幂改进，亦不假设两个极限本身有尺度律。

**单侧结论。**
$$
    \boxed{\quad
         j_X(f)\ge j_Y(f)\quad(f\in\mathcal U)
           \qquad\Longrightarrow\qquad
         X\ \stackrel{\rm law}=c Y\quad(c>0).
    \quad}                                                         \tag{1}
$$
因此，若已经得到一枚实际 CFT 极限 $Q$，只须对每一枚其它极限 $X$，能把所有窗的一格读数与 $Q$ 的对应读数按同一方向比较。方向可依 $X$ 而定。这里没有证明实际格距有这种序。

## 横向收窄产生两个可独立调节的方差

对任意一枚极限 $X$，写协方差为平移不变的正核 $\kappa_X(dz\,du)$。具体地 $E X(f)X(g)=\langle\kappa_X,\check f*g\rangle$，$\check f(x)=f(-x)$。这是正 Radon 测度，可由非负原格二点核取模糊极限。归一在任一固定三维正窗时，原格对应的测度是
$$
           \frac{R^{-3}}{B_R^2}\sum_{i}G(i)\delta_{i/R},
                     \qquad B_R^2\asymp\chi_R/R^3 .
$$
平稳性把两份格和化为卷积，测试窗的 Riemann 余项由紧盒上的一致质量上盖消掉。该上盖由盒和及滑动界直接给出。离原点后，测度有密度，满足
$$
       \kappa_X(x)\gtrsim_X |x|^{-1}\quad(0<|x|\le1),
          \qquad
       \kappa_X(x)\lesssim_X |x|^{-1}\quad(|x|\ge1),
                                                                    \tag{2}
$$
且每个正距紧环上有上盖。这些不等式在环上由上述两条尺度输入传递，取小半径时用 $\chi_{\delta R}/\chi_R\gtrsim\delta^2$。证明不必排除原点的原子。

取光滑紧支横向概率窗 $m\ge0$，$m_\epsilon(u)=\epsilon^{-2}m(u/\epsilon)$。把 $\kappa_X$ 乘以 $\check m_\epsilon*m_\epsilon$ 后沿横向积分，得 $K^X_\epsilon(dz)$。令 $C_X(\epsilon)=K^X_\epsilon([-1,1])$。由 (2)，$C_X(\epsilon)\gtrsim_X\log(1/\epsilon)$，因为 $m_\epsilon$ 的自相关总质量一，支在 $O(\epsilon)$，在 $C\epsilon<|z|<1/2$ 积分即可。对每个固定正距紧区间，$K^X_\epsilon$ 质量一致有界，故
$$
                  K^X_\epsilon/C_X(\epsilon)
                           \ \longrightarrow\ \delta_0
                    \qquad\text{在紧支连续测试下}.                 \tag{3}
$$

取一张非负光滑紧支的一维偶窗 $\phi$，在正半轴非增，$\|\phi\|_2=1$，令
$$
     h_{\epsilon,L}(z,u)=L^{-1/2}\phi(z/L)m_\epsilon(u),
              \qquad t=\|\phi'\|_2^2/L^2 .
$$
对于固定 $L>0$，由 (3) 分别配对两个轴向自相关得
$$
 \frac{\operatorname{Cov}\big(X(h_{\epsilon,L}),
                 X(\partial_z h_{\epsilon,L})\big)_{\rm matrix}}
         {C_X(\epsilon)}
        \longrightarrow
            \begin{pmatrix}1&0\\0&t\end{pmatrix}.                  \tag{4}
$$
此处左端取二元向量的协方差矩阵。交叉项由平移不变恒为零。要点是分母不依赖 $L$，而 $t$ 遍历所有正数。

## 比较时只允许加同一张窗

记 $U_X=X(f)$，$W_X=X(\partial_z f)$，用 $Y$ 作相同约定。给 $f$ 加上 $k$ 份水平远移的同一细管，各乘同一正常数再除以 $\sqrt k$。和窗仍在 $\mathcal U$ 中。在 (1) 的前提中先让平移彼此远离并远离 $f$。由 (2) 及[正关联的独立逼近](absolute.md)，在各自的场里得到独立副本，允许有号导数，因为绝对值包络也有同一协方差衰减。再令 $k\to\infty$，中心极限定理把新增的两项变成以细管协方差为矩阵的独立于 $(U_X,W_X)$ 的高斯向量。四阶矩上盖给一致可积。这里每次比较在两场使用完全相同的系数。

取 $\epsilon\downarrow0$ 的一列，使 $C_X/C_Y\to b\in[0,\infty]$。若 $b<\infty$，取共同倍数 $\sqrt{s/C_Y(\epsilon)}$。记 $Z$ 为独立标准正态，置
$$
 A_X(s,t;f)=
    \frac{E[|U_X+\sqrt{s}Z|W_X^2]+st E|U_X+\sqrt{s}Z|}
           {E|U_X+\sqrt{s}Z|^3}.
$$
由 (4) 和高斯两项相互独立，
$$
                   A_X(bs,t;f)\ge A_Y(s,t;f) \quad(s,t>0).          \tag{5}
$$
若 $b=0$，左端与 $t$ 无关，右端随 $t$ 无界，矛盾。若 $b=\infty$，改取倍数 $\sqrt{s/C_X(\epsilon)}$，得 $A_X(s,t;f)\ge j_Y(f)$。先送 $t\downarrow0$ 再送 $s\to\infty$，左侧趋零，右侧严格正，见[零场距离 (5)](zero-distance.md)。故 $0<b<\infty$。将 $X$ 改为 $b^{-1/2}X$，仍有 (1) 的前提，此时 (5) 两端取同一个 $s$。

## 两种热流迫使取等

将 $f$ 沿轴卷积方差 $v$ 的高斯得 $f_v$，$f_0=f$。沿线对称递减截断可将 (5) 传给 $f_v$。写
$$
 D(v,s)=\log\|X(f_v)+\sqrt{s}Z\|_3
          -\log\|Y(f_v)+\sqrt{s}Z\|_3 .
$$
固定噪声方差，把整张窗沿轴平移不改变加噪读数的分布。故[三阶热公式 (4)](third.md)仍适用。噪声方向微分用一维高斯热方程，$\partial_s E|U+\sqrt{s}Z|^3=3E|U+\sqrt{s}Z|$。将两项代入 (5)，得到
$$
                    -\partial_vD(v,s)+st\,\partial_sD(v,s)
                          \ \ge\ 0\qquad(t>0).                    \tag{6}
$$
送 $t\downarrow0$ 与 $t\to\infty$，分别得到 $D$ 随 $v$ 非增，随 $s$ 非减。固定 $v$ 时 $s\to\infty$ 给 $D\to0$。固定 $s>0$ 时 $v\to\infty$ 也给 $D\to0$，因为 (2) 给长向平均的方差 $O_f(\log(2+v)/\sqrt v)$，Wick 给三范数趋零。前一端说明 $D\le0$，后一端说明 $D\ge0$。

故每一张允许窗加任意强度独立高斯后的三阶绝对矩都相同。对 $s$ 再微分两次得 $3 E\exp[-U^2/(2s)]/\sqrt{2\pi s}$，由 Laplace 唯一性和翻号恢复单窗律。用[对称窗的极化及远镜像](zero-distance.md#从对称递减窗到全部混合矩)恢复全场。这证明 (1)。

## 对稀疏偏离的直接限制

令 $J_R$ 取[零场一格式 (1)](third.md)，也可直接取[零场距离 (1)](zero-distance.md)的 $R^2\Pr(L=1)$。若 $Q$ 为一枚已知极限，则
$$
  \boxed{\quad
      \mathrm C\quad\Longleftrightarrow\quad
        \liminf_{R\to\infty}
          [J_R(f)-j_Q(f)] [J_R(g)-j_Q(g)]\ge0
                                \quad(f,g\in\mathcal U).
       \quad}                                                      \tag{7}
$$
沿任一场收敛列，(7) 给所有偏差两两乘积非负，故同号，由 (1) 即得。反之由零次齐次性。若 $Q$ 固定而 C 失败，每一个不同的极限 $X$ 都迫使两张固定窗相对于 $Q$ **同时**向相反方向偏离，且有固定余量。由紧倍率换元，该偏离在同一列半径附近的一段固定正对数宽度上都成立。在实际极限集内避开 $Q$ 的任一紧子集上，用有限开覆盖即可把两张窗改为有限表，并取统一正余量和宽度。该结论仍允许这些区间的对数密度为零。
