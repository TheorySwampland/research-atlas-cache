# 积分波的质量能量与全倍率式

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。沿用[速度 (1)–(3)](speed.md)、[实轴加强 (2)](real.md)、[主稿的投影恒等式 (4)](../strip.md)的条件。另用 02 [调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)（`bd98dc04`）、[内部质量型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md)（`d1fd14a0`）和 08 [长度乘子公式 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)（`5bd4a32b`）。各上游保留候选状态。以下的标量投影只用长度乘子的双对易子，避免假设角联络是算子或与角能量强对易。

## 结论

令 $\psi_{p}(\lambda)=(1-(1+p\lambda)e^{-p\lambda})/\lambda$，$p>0$。记
$$
      j_{p}=U_{p}-\psi_{p}c=p^{2}\int_{0}^{\infty}R W_{p}(R)dR,
           \qquad D(s)=X(s)-P_{+}(s) .
$$
$W_{p}$ 是[实轴导数稿 (2)](derivative.md)的两列带号和。$M$ 是内部质量。令 $p=e^{s/2},r=e^{-s/2}$，则
$$
   \boxed{\begin{aligned}
       \langle M j_{p},M j_{r}\rangle+\cosh(s)\langle j_{p},j_{r}\rangle
         &=\tfrac12(\partial_{s}^{2}-1/4)\big(\sinh^{2}(s)D(s)\big),\\
       \|(1+M^{2})^{1/2}j_{1}\|^{2}
         &=D(0)=\int_{0}^{\infty}2R\|W_{1}(R)\|^{2}dR .
   \end{aligned}}                                                    \tag{1}
$$
两式对横反射的奇、偶部分分别成立。分部使用时 $D$ 也换成相应一列尾投影的核，奇部 $D^{o}=(P_{-}-P_{+})/2$，偶部 $D^{e}=X-(P_{+}+P_{-})/2$。这里允许总质量无穷。特别，取 $\int R f(R)dR$ 在这类投影波上的质量能量精确等于原投影的加权平方积分。

## 只用长度的标量行

写 $z=Z_{1}$，$a(\lambda)=\langle c,\lambda z(\lambda)\rangle$，$u(\lambda)=\langle c,U_{1}(\lambda)\rangle$，实轴取实配对。对 $\chi\in C_{c}^{\infty}(0,\infty)$，先由 $Z=c/\lambda$ 的局部调和性和双对易子，
$$
      \|M(\chi c)\|^{2}
          =\delta\int_{0}^{\infty}
                  \big(|\chi'|^{2}+2|\chi|^{2}/\lambda^{2}\big)d\lambda .
                                                                    \tag{2}
$$
确实 $\chi c=(\lambda\chi)Z$，原式为 $\int |(\lambda\chi)'|^{2}\|Z\|^{2}d\lambda$，按长度读数分部即可。于是 $\psi_{p}c$ 在质量一阶域内，由两端截断在 (2) 图中逼近。还有
$$
   \boxed{\quad
      \langle M(\chi c),M U_{1}\rangle+\langle\chi c,U_{1}\rangle
        =\int_{0}^{\infty}\chi(\lambda)
          \left(\frac{\delta}{\lambda}
             +a'(\lambda)+\lambda^{2}
                    \int_{\lambda}^{\infty}\frac{a(t)}{t^{2}}dt\right)d\lambda .
      \quad}                                                       \tag{3}
$$

证明。以下等式先在单纤维上按局部质量型计算。对正紧长度带，02 调和近似给 $M^{2}Z=0,\ (M^{2}+1)z=0$ 作为局部型方程。具体地，近似的源项支在趋零的长度段上，在正紧带的函数范数中收敛。对两个近似之差 $w$，用实光滑紧支 $\eta$，有 $\|M(\eta w)\|^{2}+p^{2}\|\eta w\|^{2}=\|\eta'w\|^{2}$，其中 $p=0,1$，故是局部图收敛。真实单纤维质量增长和 02 [单条切线的截断](../../20261211-ising-c4-02-entropy/balance/zero.md)足以传递。对任一测试乘子 $G=G(\lambda)$，取 $g=G'/(2\lambda)$，按型有
$$
      [M^{2},G]=g[M^{2},\lambda^{2}]-2\lambda g' .
$$
这是长度乘子双对易式的链式版本。可将 $G$ 写成 $\lambda^{2}$ 的光滑紧支函数，先对指数用二重对易子为乘子而三重为零，再积分 Fourier 反演。由此对正紧带上的 $G$，
$$
    \langle Z,g[M^{2},\lambda^{2}]z\rangle
        =\langle Z,G z\rangle+
                      \langle Z,2\lambda g' z\rangle .               \tag{4}
$$
左侧第一槽为 $gZ$。右侧第一项用 $\langle Z,[M^{2},G]z\rangle=\langle Z,G z\rangle$，此处以调和方程和局部图截断读取。

给定 $g(\lambda)=\lambda\chi(\lambda)$，取 $G(\lambda)=\int_{0}^{\lambda}2t g(t)dt$。它在大长度为常数，故可先在远端再加光滑二幂截断后恢复 (4)。确实高端附加带上的 $z$ 范数由 02 [单纤维尾界 (2)](../../20261211-ising-c4-02-entropy/balance/zero.md)指数衰减，$Z$ 的带范数为 $O(R^{-1/2})$。两者的稍小带上质量图上盖用上述局部恒等式即可，任意固定多项式乘因子可以吸收。现在按单纤维向量式
$$
            U_{1}=\tfrac12\lambda^{2}z+
                     (1+M^{2})^{-1}(v_{1}-2v'_{1})
$$
与 $\chi c=g Z$ 配对。$v'_{1}$ 为动量导数。首项乘 $1+M^{2}$ 后在该紧带恰给 (4) 左侧的一半。其余为 $v_{1}-2v'_{1}=Z-z+2F'$，见[径向稿 (4)](radial.md)前的各式。这些配对可以对中心积分。紧带上用[径向稿的两个互补权](radial.md#两个互补的权)，高端用 02 混合稿的 $\|\Pi_{R}Z\|_{L^{1}(m)}\lesssim R^{-1/2}$ 及 $z$ 的逐纤维一致指数上盖。左侧全波已经在普通质量图中，$M$ 与中心分解相容。这样 (4) 首项的一半给
$$
        \int_{0}^{\infty}\chi(\lambda)\lambda^{2}
                           \int_{\lambda}^{\infty}a(t)t^{-2}dt\,d\lambda ,
$$
次项的一半给 $\int\chi(a/\lambda-a')d\lambda$。其余项给 $\int\chi(\delta/\lambda-a/\lambda+2a')d\lambda$，合并即 (3)。没有将 $M^{2}U_{1}$ 本身当作二次向量。

## 两个参数的交叉

写 $a_{p}(\lambda)=a(p\lambda)$，$L_{pr}=\int_{0}^{\infty}a_{p}(\lambda)e^{-r\lambda}d\lambda$，
$$
       I_{rp}=\frac{2}{r^{2}}\int_{0}^{\infty}
                    a_{p}(\lambda)\psi_{r}(\lambda)\frac{d\lambda}{\lambda}.
$$
$I_{rp}$ 即[余弦稿](cosine.md)的 $I(r,p)$。记
$$
    \mathcal E(v_{p},w_{r})
         =\langle M v_{p},M w_{r}\rangle
                             +\tfrac12(p^{2}+r^{2})\langle v_{p},w_{r}\rangle ,
$$
这里 $v_{p},w_{r}$ 暂作两槽的占位。由 (3) 伸缩到参数 $p$，用 $\chi=\psi_{r}$，
$$
 \begin{aligned}
   \langle M U_{p},M(\psi_{r}c)\rangle+p^{2}\langle U_{p},\psi_{r}c\rangle
      ={}& p^{2}\int\psi_{r}(\lambda)
          \left(\frac{\delta}{\lambda}+a_{p}'(\lambda)
                 +p^{2}\lambda^{2}\int_{\lambda}^{\infty}
                                      \frac{a_{p}(t)}{t^{2}}dt\right)d\lambda\\
      ={}& p^{2}r\delta+p^{3}B+p^{2}(p^{2}-r^{2})L_{pr}
                              +\tfrac12 p^{2}(r^{2}-3p^{2})I_{rp}.
 \end{aligned}                                                       \tag{5}
$$
$a_{p}'$ 为长度导数。具体用
$$
   \psi'_{r}=r^{2}e^{-r\lambda}-\psi_{r}/\lambda,\qquad
   \int_{0}^{t}\lambda^{2}\psi_{r}(\lambda)d\lambda
                   =t^{2}/2+t^{2}e^{-rt}-3t\psi_{r}(t)/r^{2}.
$$
分部可先乘正紧带截断，再按 (2) 的强图收敛和 $\int|a|<\infty$ 去掉。另由[余弦稿 (6)](cosine.md)，按伸缩有
$$
     2\langle c,U_{p}(\lambda)\rangle
               =p^{2}\lambda a_{p}(\lambda)
                  -\lambda^{2}\left(\frac{a_{p}(\lambda)-\delta}{\lambda}\right)'' .
$$
移两次导数到 $\lambda^{2}\psi_{r}$，与余弦稿及实轴加强稿的标量测试相同，得
$$
       2\langle U_{p},\psi_{r}c\rangle
            =2pB-(p^{2}+3r^{2})L_{pr}
                               +(p^{2}-r^{2})r\partial_{r}L_{pr}+2r\delta .
$$
这一步的截断误差在短端用 $\psi_r=O(\lambda)$ 与 $a_p$ 局部可积，长端的常数 $\delta$ 用 $\lambda^{-1}$ 衰减，余下用 $a_p$ 的可积性。合并得到
$$
 \begin{aligned}
   \mathcal E(U_{p},\psi_{r}c)
     ={}&\tfrac12(p^{2}+r^{2})(p B+r\delta)
             +\tfrac14(p^{2}-r^{2})(5p^{2}+3r^{2})L_{pr}\\
       &-\tfrac14(p^{2}-r^{2})^{2}r\partial_{r}L_{pr}
                    +\tfrac12 p^{2}(r^{2}-3p^{2})I_{rp}.
 \end{aligned}                                                       \tag{6}
$$

## 化到对数尺度

令 $p=e^{s/2},r=e^{-s/2}$，则 $I_{rp}'=3I_{rp}/2-2L_{pr}$，$L_{pr}'=-L_{pr}/2-r\partial_{r}L_{pr}$，此处左端撇号改表 $s$ 导数。于是 (6) 最后三项之和恰为
$$
           -\tfrac12(\partial_{s}^{2}-1/4)(\sinh^{2}(s)I_{rp}).
$$
而 (2) 的极化及 $(-\partial_{\lambda}^{2}+2/\lambda^{2}+p^{2})\psi_{p}=p^{2}/\lambda$ 给 $\mathcal E(\psi_{p}c,\psi_{r}c)=\delta(p^{2}r+r^{2}p)/2$。把 (6) 与交换参数的式子相加，再减此纯标量项，全部 $\delta$ 常数合成 $\delta\cosh(3s/2)$。这正是 $\tfrac12(\partial_{s}^{2}-1/4)$ 作用于 $2\delta\sinh^{2}(s)/(p+r)$。由 $X=I_{rp}+I_{pr}-2\delta/(p+r)$，
$$
 \begin{aligned}
  \mathcal E(U_{p},\psi_{r}c)+\mathcal E(\psi_{p}c,U_{r})
                       -\mathcal E(\psi_{p}c,\psi_{r}c)
       =B\big(\cosh(3s/2)+\cosh(s/2)\big)
                    -\tfrac12(\partial_{s}^{2}-1/4)(\sinh^{2}(s)X).
 \end{aligned}
$$
从[速度方程 (2)](speed.md)中减去即得 (1)。将 $U_{r}$ 换成 $U_{-r}$，交叉值不变，右边只将 $P_{+}$ 换成 $P_{-}$，因 $\psi_{r}c$ 横反射偶。两式相加、相减即为分列结论。

**范围。** 这是一条真实质量图中的等距关系。右边可由尾波读出，但它没有给出 $M$ 在整份尾投影上的算子作用。尚未由 (1) 得出损失为零。
