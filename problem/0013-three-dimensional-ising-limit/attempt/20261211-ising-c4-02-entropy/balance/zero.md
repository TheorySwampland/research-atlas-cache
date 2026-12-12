# 非不变情形的零动量接触

ising-c4-02，Lacia。候选稿。采用[有限轨道窗](ward.md)与[有限窗色散](dispersion.md)的输入，把[主端接触稿 (1)–(6)](../contact.md)用到单枚实际切线。推导顺序为先有每一平滑权下的色散式，再用本页的有限窗接触式拆回单纤维。以下不在同一纤维上使用伸缩对称。

## 质量波及边界项

用 $\Lambda=\sqrt\kappa$，$\Pi_R=\mathbf1_{\Lambda>R}$。对固定 $X$，标签 $t,w,\ell$ 写在质量函数前时指 $J_{t,X},J_{w,X},J_{\ell,X}$。有限窗时用对应 $J_{*,I}$。记 $\nu(q)=I-\mu(q)$，$P=I-\mu(\{0\})$。$P$ 一般只是正压缩。

在[单纤维稿 (1)](fiber.md)中，投影由 $\sqrt h$ 改为 $\sqrt\kappa$ 仍成立，因在可交换表示中 $\kappa\le h$。按[有限轨道窗 (4)](ward.md)和原来的拆回证明，同一结论适用于 $t$。$w$ 有正弦支撑，$c=t+\ell/2$ 有余弦支撑。令 $Z$ 表 $t1$ 在 $\Lambda>0$ 上的局部边界值，即在 $R>0$ 上定义
$$
  \Pi_R Z=\Pi_R\,t\!\left[\frac{\sin(MR)}{MR}\right]
           =-\tfrac12\Pi_R\,\ell\!\left[\frac{\sin(MR)}{MR}\right].
                                                                    \tag{1}
$$
这里按[单纤维稿末节](fiber.md)的余弦变换逼近，故 $R$ 增大时以投影相容。可把 $\sin(MR)/(MR)$ 换成任意 $H_0(\epsilon M)$，其中 $H_0$ 是光滑紧支偶窗的余弦变换，$H_0(0)=1$，$\epsilon$ 小到其长度支撑不超过 $R$。没有断言 $t1$ 在 $\Lambda=0$ 上是向量。

用[有限窗色散稿](dispersion.md)的 $v_r$，置 $Z_r=Z-v_r$。则 $r\ne0$ 时
$$
 \begin{split}
       \|\Pi_R Z_r\|&\le C R^{-1/2}e^{-|r|R/2},&
       \|\Pi_R Z\|&\le C R^{-1/2},\\
       \|\kappa Z_r\|&\le C |r|^{-3/2},&
       \|\Lambda Z_r\|&\le C |r|^{-1/2},\\
       \|\nu(q)Z_r\|&\le C\min(|q|^{1/2},q^2|r|^{-3/2}),&
       \|\nu(q)Z\|&\le C |q|^{1/2}.                               \tag{2}
 \end{split}
$$
常数与 $X$ 无关，单位长度有限窗时再乘 $\|\omega\|_\infty^{1/2}$。另有 $\nu(q)Z_r/q^2\to\kappa Z_r/2$ 在范数中成立。

## 单纤维尾界的核验

令 $a=|r|$。按[接触稿 (3)](../contact.md)，在 $\Pi_R$ 下可以把 $Z_r$ 写成
$$
       \sqrt{\pi/2}\,\Pi_R
        \left\{t\mathcal H[\mathbf1_{s>R}(s^{-1}+a)e^{-as}]
                   +w\mathcal S[\mathbf1_{s>R}r e^{-as}]\right\}.
$$
先对 (1) 的紧支光滑版本作 $\mathcal H\mathcal C=P_{\rm Hardy}-I$，在 $s>R$ 得 $\sqrt{\pi/2}/s$。对 $v_r$ 的第一项用余弦变换
$\mathcal C[a e^{-as}]=\sqrt{2/\pi}\,a^2/(M^2+a^2)$ 和同样的 Hardy 公式。$s=0$ 附近所减去的长度函数均有界，在 $[0,R]$ 上分片光滑。正弦项同理。上述支撑所需的投影消去可先用 $C_c^\infty(0,R)$ 逼近每份被减项，保持长度函数的一次范数和变差有界。其 $\mathcal H$ 变换在大 $M$ 处至多 $C_R(1+\log M)/M$，由余弦部分的分部积分和正弦除以 $Ms$ 的直接积分，$\mathcal S$ 变换也满足此上盖。故在任意实际 $d\rho_{j,X}$ 中以支配收敛传递。整段的变换恒等式可先按 $dM$ 使用，因变换在 $M>0$ 连续，故对任意单纤维质量测度仍相同。

两份长度尾的变换连同 $\sqrt{\pi/2}$ 系数分别为
$$
 \begin{aligned}
 f_{r,R}(M)&=e^{-aR}
       \left[\left(1+\frac{a R M^2}{a^2+M^2}\right)
                   \frac{\sin(MR)}{MR}
                        -\frac{a^2\cos(MR)}{a^2+M^2}\right],\\
 g_{r,R}(M)&=r e^{-aR}\frac{M\cos(MR)+a\sin(MR)}{a^2+M^2}.
 \end{aligned}                                                      \tag{3}
$$
首式用 $s^{-1}(\sin(Ms)/(Ms)-\cos(Ms))=-\partial_s(\sin(Ms)/(Ms))$。二者绝对值都至多 $C e^{-aR/2}\min(1,(MR)^{-1})$。由 $\rho_{j,X}([0,L])\le C L$ 按 $M\asymp 2^n/R$ 求和即得 (2) 首行。此论证没有从有限窗二次平均直接推出逐点界。

由谱层积分得 (2) 次行。在交换表示中 $|\nu(q)|\le\min(2,q^2\Lambda^2/2)$，这是概率的一阶矩为零和二阶矩为 $\kappa$ 的结果。按 $\Lambda$ 二幂段求和或用次行得最后一行。每个谱点上 $\nu(q)/q^2\to\kappa/2$，按 $\kappa Z_r$ 的范数支配即得强极限。零谱上的 $\nu$ 恒为零。

## 无歧义接触式

用有限窗压缩或单纤维压缩分别表示 $[\,\cdot\,]_\ell,[\,\cdot\,]_\pm$，约定见[有限窗色散稿](dispersion.md)。设 $v=q+r$，$qr\ne0$。则
$$
 \begin{aligned}
   r^2[\nu(q)Z_r]_\ell
      &=q^2[\nu(r)Z_q]_\ell,\\
   \frac{(v+iM)^2}{q^2}[\nu(q)Z_r]_+-C(r)
      &=\frac{(v-iM)^2}{r^2}[\nu(r)Z_q]_- -C(-q),                  \tag{4}\\
   [\nu(r)Z]_\ell&=\tfrac{r^2}2[\kappa Z_r]_\ell,\\
   C(r)&=\tfrac12(r+iM)^2[\kappa Z_r]_+
                       -\frac{(r-iM)^2}{r^2}[\nu(r)Z]_- .          \tag{5}
 \end{aligned}
$$
$C(0)=0$。每条式子先在任一正质量紧带上理解。

证明先在平滑权的有限窗中用[有限窗色散式](dispersion.md)与 (2)。把 $\mu(q)v_r$ 换成 $\nu(q)Z_r$ 只改分离多项式。标量式乘回 $q^2,r^2$ 约定下，对任一大动量只有 $O(\sqrt{|q|})$ 或 $O(\sqrt{|r|})$ 增长，且在任一轴上为零。故分离项为零。自旋二同理只留每变量至多二次，轴上二阶消失使除回 $q^2r^2$ 后只剩 $F(r)+G(q)$。沿 $r=-q$ 用横反射得 $G(q)=-F(-q)$，而沿 $q\to0$ 用 (2) 的强极限即得 (5)。有限阶分离降次的插值细节见[接触稿 (4)–(5)](../contact.md)，其中仅用输出到正质量紧带的有界性，没有使用精确常数 $D$。各 $\omega$ 之间的拆回按[色散稿末节](dispersion.md)。这样先取得单纤维 (1) 型色散式，再用同一个前向推导取得单纤维 (4)–(5)。

还保留大动量恒等式
$$
 C(r)-C(s)+[P(v_r-v_s)]_+
       =-\lim_{L\to\infty}\frac1L\int_L^{2L}
                 q^2\left[\left(\frac{\nu(r)}{r^2}
                                   -\frac{\nu(s)}{s^2}\right)Z_q\right]_-
                      \,dq .                                      \tag{6}
$$
先对 (4) 取 $r,s$ 两式的差，$q^{-2}(q+r+iM)^2-1$ 在正紧带上为 $O(1/q)$，配以 (2) 误差趋零。共同的 $\nu(q)$ 取区间平均后强趋于 $P$。另一端的大动量平方替换误差 $O(L^{-1/2})$ 由 $\|\nu(r)Z_q\|\le C_r q^{-3/2}$。这与[主端 (6)](../contact.md)相同，全程不使用固定纤维的伸缩不变性。

**局限。** 在单纤维上，主端接触稿 (7) 后将 $Z_q$ 伸缩回 $Z_1$ 的操作会同时改变纤维。仅在固定 $X$ 上给出一次小长度界尚不能直接交换这一极限。
