# 双面距离的 Fisher 信息与分离应力

取[双面稿](bridge.md)的实际切线 $X$，不假设尺度律。这里用该稿的候选输入和 t13t [偶混合 (3)][mix]。与有号外配对的区别在于，计算全部真实片记录下距离得分的二次矩时，片的外缘确实能略去。

## 结论

记 $I=(a,b)$，$s=b-a>0$，$m_I=(a+b)/2$。将距离得分读数记成

$$
   P_I(z)=E[T_{33}(z,m_I)\mid \xi_a,\xi_b],\qquad z\in\mathbb R^2 ,
$$

仍用两张**全真面**，定义见[双面稿 (1)](bridge.md)。设 $Q_L=(-L/2,L/2)^2$，$\mathcal A_{I,L}$ 为这两个面在 $Q_L$ 上的全部记录，$\mathscr S_{I,L}$ 为这一对有限片的联合律对 $s$ 的对数导数，采用[双面稿 (9)](bridge.md)的版本。定义

$$
 \mathcal I(s)=\int_{\mathbb R^2} E[P_I(z)P_I(0)]\,dz .
$$

积分绝对收敛。有不依赖于切线及长度的 $c,C>0$，使得

$$
 \boxed{\quad
    c s^{-4}\le\mathcal I(s)\le C s^{-4},\qquad
    \left| L^{-2} E\mathscr S_{I,L}^2-\mathcal I(s)\right|
            \le C s^{-4}(s/L)^{2/5}\quad(L\ge s).
       \quad}                                                      \tag{1}
$$

对两个正长有界区间 $I,J$，记
$[P_I,P_J]=\int E[P_I(z)P_J(0)]\,dz$。有

$$
 \begin{aligned}
   [P_I,P_J]&=\mathcal I(|J|) && (I\subseteq J),\\
   [P_I,P_J]&=0 && (I\cap J=\varnothing),\\
   \mathcal I(s+t)^{-1}
             &\ge \mathcal I(s)^{-1}+\mathcal I(t)^{-1}
                            && (s,t>0).
 \end{aligned}                                                     \tag{2}
$$

第二式允许相邻区间共用一张端面。对分开区间还保留未积分的精确等式

$$
      E[P_I(z)P_J(0)]
          =\langle T_{33}(z,m_I) T_{33}(0,m_J)\rangle .             \tag{3}
$$

## 区间外的配对

给 $u\in I$，记 $P_I^u(z)=E[T_{33}(z,u)\mid\xi_a,\xi_b]$。若 $Y$ 只读 $t\le a$ 或 $t\ge b$ 所组成的区域，即可同时读两侧，则

$$
                 E[P_I^u(z)Y]=\langle T_{33}(z,u)Y\rangle .         \tag{4}
$$

确实，在 $I$ 内给点插入取有界壳代表，按[单面分隔][plane]先给出一面再给另一面，得到内外在这两面下条件独立。以下只需有界 $Y$。对另一个区间的两面及壳代表先后使用 (4)，得到 (3)。两中心的代表取在互离的小球内，免去了应力接触项。

对任意两个固定区间，包括部分重叠及重合的情形，都有

$$
 E[P_I(z)P_J(0)]
     =\langle T_{33}(z,m_I) T_{33}(0,m_J)\rangle
                       +O_{I,J,N}(|z|^{-N})\qquad (|z|\to\infty).
                                                                    \tag{5}
$$

左侧在全平面有界，右侧的分离二点在远处为 $O(|z|^{-6})$。为证 (5)，先按[双面稿 (1)](bridge.md)把两个条件读数都换成以各自中心为心、半宽 $|z|/16$ 的两片读数。然后按[该稿 (4)](bridge.md)先后把它们换成点插入的固定小壳代表，误差仍小于任意负幂。每次另一组记录都在所用立方之外。最后的远处上盖将两个点代表各换到半径为两点间距足够小的固定倍数，用[点代表 (1)][point]即可。以上也可将任一 $T_{33}$ 改成其它张量分量，或把中点改成区间内给定位置，常数对该位置的紧子区间一致。

特别地，所有 $[P_I,P_J]$ 均绝对收敛。这是半正定型，因为由平稳性和可积性，

$$
  [P_I,P_J]=\lim_{L\to\infty} L^{-2}
          E\left[\int_{Q_L} P_I(z)\,dz\int_{Q_L} P_J(w)\,dw\right].
                                                                    \tag{6}
$$

平面平移在二次空间上强连续，可先对有界连续柱函数由场的均方平移连续性得到，所用积分也可看成二次空间积分。

## 时间区间

若 $I\subseteq J$，按 (4)，$[P_I,P_J]$ 等于下式在 $u=m_I$ 的值，

$$
         \int_{\mathbb R^2}\langle T_{33}(z,u)P_J(0)\rangle\,dz ,
                         \qquad u\in J .
$$

该值与 $u$ 无关。先在 $z$ 用半径 $R$ 的光滑截断，按[分离处守恒][stress]，$\partial_u$ 可换成 $-\sum_{j=1}^2\partial_{z_j}T_{j3}$ 作用在相应分量上。将水平导数移至截断，按 (4)–(5) 的远处界，在 $u$ 的任一紧子区间上一致趋零。对无界支撑的 $P_J(0)$，每个紧集上的配对可先用有界片近似，再用点代表与导数上盖传递。取 $u=m_J$ 得 (2) 首行。

若 $I\cap J=\varnothing$，由 (3)，先把其中第一个点沿与第二点分开的方向在时间上移至无穷远。由同一守恒和截断，水平积分不变，而绝对积分至多为两个时间之差绝对值的负四次幂乘常数。因此积分为零。

最后在长度 $s+t$ 的整个区间内取相邻的两个子区间，长度分别为 $s,t$。它们的 $P$ 在 (6) 中正交，且与整个区间的内积都等于 $\mathcal I(s+t)$。待下节证毕严格正性后，Bessel 不等式给出

$$
         \mathcal I(s+t)^2
               \left(\frac1{\mathcal I(s)}+\frac1{\mathcal I(t)}\right)
                                  \le\mathcal I(s+t).
$$

这给出 (2) 末行。

## 二次型的严格下盖

把单位换成 $s$，先考虑长度一。应力点的空间单位换算乘 $s^{-3}$，按[分离应力 (3)][stress]，给定磁迹的资料不受磁场乘正常数影响。因此

$$
        \mathcal I_X(s)=s^{-4}\mathcal I_{X_{[s]}}(1).
$$

(5) 给出统一上盖。取 $I=(-1/2,1/2)$。令 $f$ 为支在半径 $1/4$ 圆盘内的非负光滑平面概率窗，$F$ 为这枚窗的线性磁读数。令 $Y(z)$ 为两面同移后的 $F$ 的乘积，减去均值。按[双面稿 (3)](bridge.md)，

$$
    \int E[P_I(z)Y(0)]\,dz
        = \left.\partial_h E[F(\xi_0) F(\xi_h)]\right|_{h=1}
        \le -c_0 <0 .                                              \tag{7}
$$

常数对实际切线一致。确实 $K_X(r)=E[X(0)X(re_3)]$ 非增、凸，由分离面间的反射正性和磁窗缩点即可得到。由 $K_X(1)=1$ 与严格滑动幂，取共同 $M_0>2$ 使 $K_X(M_0)\le K_X(2)/2$，且 $K_X(2)\ge c>0$。故 $1\le r\le2$ 上 $-K_X'(r)\ge c/(2M_0)$。在 (7) 两面的距离为 $\sqrt{h^2+|x-y|^2}$，对 $h$ 微分时的因子也有固定正下界。由点上盖和固定磁窗矩，(7) 的被积函数绝对值至多 $C(1+|z|)^{-3}$。

取非零实光滑紧支函数 $q$，$q_L(z)=q(z/L)$，$U_L=\int q_L P_I$，$V_L=\int q_L Y$。由 (7) 和一致可积尾，对充分大 $L$，$|E U_L V_L|\ge c_1 L^2$。固定窗磁矩和[偶混合 (3)][mix]给

$$
    |E[Y(0)Y(z)]|\le C(1+|z|)^{-2\alpha},
                  \qquad E V_L^2\le C L^{4-2\alpha},
$$

其中取 $1/2<\alpha<3/4$。在远端用到的面迹可从固定小邻域的体读数逼近。另一方面，因 $E[P_I(0)P_I(z)]$ 有可积二阶空间矩，由

$$
 \left|\int q_L(w)q_L(w+z)\,dw-L^2\|q\|_2^2\right|
             =\tfrac12\|\tau_z q_L-q_L\|_2^2
             \le \tfrac12 |z|^2\|\nabla q\|_2^2
$$

得到 $E U_L^2=L^2\mathcal I(1)\|q\|_2^2+O(1)$。故 Cauchy 给

$$
                   c_2 L^{2\alpha}
                       \le L^2 \mathcal I(1)\|q\|_2^2+C .
$$

取共同充分大的一个 $L$ 即得所需的统一正下界。

## 有限片侧边

仍取 $s=1$。记 $\mathcal A=\mathcal A_{I,L}$。由[双面稿 (9)](bridge.md)前的距离对数导数表示，

$$
                     \mathscr S_{I,L}
                  =\int_{\mathbb R^2} E[P_I(z)\mid\mathcal A]\,dz.
$$

以下直接在实际联合律中估计。置 $w=L^{1/5}$，$L$ 充分大。距 $Q_L$ 侧边至少 $w$ 的内点，由[双面稿 (1)](bridge.md)半宽 $w$ 的局部化，将条件读数换回 $P_I(z)$ 有任意 $C_N w^{-N}$ 误差，整块支付 $C_N L^2 w^{-N}$。

侧边宽 $w$ 的内外两条带的总面积为 $O(Lw)$。由 (5)，任意有限面积集合 $B$ 满足

$$
                  \left\|\int_B P_I(z)\,dz\right\|_2
                                        \le C |B|^{1/2} .
$$

这些读数给定 $\mathcal A$ 后积分仍有相同上盖，因条件期望为压缩。所以两条带的费用至多 $C(Lw)^{1/2}$。外侧余部只用点上盖，对 $\ell=\operatorname{dist}(z,Q_L)\ge w$，

$$
         \|E[P_I(z)\mid\mathcal A]\|_\infty\le C\ell^{-3},
   \qquad \int_w^\infty C(L+\ell)\ell^{-3}\,d\ell\le C' L/w^2 .
$$

于是

$$
      \left\|\mathscr S_{I,L}-\int_{Q_L} P_I(z)\,dz\right\|_2
                                            \le C L^{3/5}.         \tag{8}
$$

后一个积分的方差为 $L^2\mathcal I(1)+O(L)$，只需用 (5) 及
$|Q_L|-|Q_L\cap (z+Q_L)|\le C L|z|$。结合 (8) 给出 (1)。恢复 $s$ 时，距离导数多出 $1/s$，方片边长改为 $L/s$，两张面上的磁场改同一固定单位只改记录的坐标，不对该单位微分。

## 适用范围

由 (1)–(2) 得到的是 Fisher 信息及在真实律中由整片得分引起的二阶波动。对于[双面稿 (2)](bridge.md)的三次外响应，直接乘 $H$ 在半宽 $L$ 上的费用，(8) 不能保证误差为 $o(L^2)$。因此 (1) 没有把 $H$ 的内部面积配对替换成有限片得分的整面积配对，也没有证明该配对为零。

[mix]: ../../20261211-conformal-locality/field/base.md
[plane]: ../../20261211-tangent-uniqueness/fk/sharp.md
[point]: ../../20261211-conformal-locality/local/point.md
[stress]: ../../20261211-conformal-locality/stress/separated.md
