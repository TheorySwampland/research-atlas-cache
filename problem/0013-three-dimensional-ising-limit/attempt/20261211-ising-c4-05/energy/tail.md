# 大推进下真面梯度的二阶矩尾

**ising-05，Lacia 第二批，2026-12-12 UTC，条件证明。** 采用[扩张窗稿 (1)–(5)](wave.md)、[有限零线段 (1)](line.md)、[势 (8)](../boost/potential.md)、[推进极限 (1)–(3)](../boost/limit.md)及其候选前提。另用 [03 两壁臂 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)的两端半盒法。上游未通审。固定一条实际磁切线。

## 结论

用[复核稿末节](audit.md#同槽正测度的定量版本)的双楔向量空间 $\mathcal D$。对 $\psi\in\mathcal D$，令 $\psi_\epsilon=B_\epsilon^*\psi$，
$$
      \nu_{\epsilon,\psi}(dz)=
             \sqrt2\epsilon E_\pi |D_z\psi_\epsilon|^2 M(dz),
                           \qquad z=(x,y).
$$
则
$$
  \boxed{\begin{aligned}
     &\lim_{N\to\infty}\ \sup_{0<\epsilon\le1}
              \int_{|z|>N}|z|^2\,d\nu_{\epsilon,\psi}=0,\\
     &\lim_{\epsilon\downarrow0}\int y^2\,d\nu_{\epsilon,\psi}
          =\int y^2\langle\psi,bG_{dy}\psi\rangle,\qquad
       \lim_{\epsilon\downarrow0}\int x^2\,d\nu_{\epsilon,\psi}=0 .
  \end{aligned}}                                                    \tag{1}
$$
还允许任意二次增长的连续窗及上述空间内两槽的极化。该空间在 $\operatorname{Dom}\sqrt A$ 图范数中稠密。上盖依赖实际的楔局域表示，暂未延伸到一般光滑能量向量。第二行由第一行和推进极限稿的弱收敛得到。下面证明第一行。

## 取不等的左右槽

取紧含在左、右楔的 Hermitian 局域有界算子 $C,J$，先作小的光滑紧支群卷积。记
$$
    \phi=C\Omega,\quad \psi=J\Omega,\quad
    Z=CJ\Omega,\quad W_\epsilon=\overline{\phi_\epsilon}\psi_\epsilon,
       \qquad \phi_\epsilon=B_\epsilon^*\phi .
$$
$\psi_\epsilon$ 同理。此节到最后一节前均不要求两槽相同。令 $\chi$ 为光滑实偶窗，沿正轴非增，在 $[-1,1]$ 等于一，$[-2,2]$ 外为零。置
$$
    f_R(x,y)=\chi(x/(2R))\chi(y/(2R))-\chi(x/R)\chi(y/R),\qquad R=2^j\ge1.
$$
$f_R$ 是两个非负乘积窗的和，在零附近的 $x$ 因子均为常数。记
$$
  h_R(y)=f_R(0,y),\qquad
  L_R=\sqrt2\epsilon\,\langle\phi_\epsilon,L_{f_R}\psi_\epsilon\rangle .
$$
欲证
$$
       \sup_{0<\epsilon\le1}\sum_R R^2 |L_R|<\infty,\qquad
       \lim_{N\to\infty}\sup_{0<\epsilon\le1}
                      \sum_{R\ge N}R^2 |L_R|=0 .                    \tag{2}
$$

用一个 $K\ge2$ 同时上盖两支撑上 $|u|,|v|,|y|,1/|u|,1/|v|$ 的固定充分大倍数。下文 $C_K$ 至多依赖 $K$、$\|C\|,\|J\|$、$\|(1+A)Z\|$ 和 (4) 所用的两份光面矩的固定多项式。换成一对按各自推进参数 $s,t$ 移动的紧支时，这些上盖至多按 $e^{N'(|s|+|t|)}$ 增长。$\|(1+A)Z\|$ 用共同平移求导即可。小于固定几何门槛 $R_0$ 的窗只需正性和总能量上盖。$R_0$ 可取 $1+\sup|y|$ 的固定倍数，推进时不变。

由推进极限稿 (3) 与势稿 (8)，有
$$
  \begin{split}
    L_R&=\sqrt2\epsilon(T_R+V_R),\\
    T_R&=\langle\phi_\epsilon,T^M_{00}(f_R)\psi_\epsilon\rangle,\\
    V_R&=\sum_{i,j=1}^2\int_0^\infty r\,dr\int
            (\partial_i\partial_j f_R)(z)\,
                     E_\pi[U_{ij}(z,r)W_\epsilon]\,d^2z .
  \end{split}                                                       \tag{3}
$$
这里 $U_{ij}(z,r)=E[T^E_{ij}(z,r)\mid\xi]$。先截断高度积分，再用势稿的型范数极限。下文的换序只对已经另外证得的绝对上盖使用。

## 有界的乘积尺度

先取 $R_0\le R\le K/\epsilon$，写 $\theta=\epsilon R$。按扩张窗稿 (1)，
$$
    \sqrt2\epsilon T_R
       =\langle\phi,(H_{h_R}+\epsilon^2 H^{\rm opp}_{h_R})\psi\rangle
                   +\mathcal R_{\epsilon,R},\qquad
     R^2|\mathcal R_{\epsilon,R}|\le C_K\theta .
$$
当 $R\to\infty$ 而 $0<c\le\theta\le K$，末项乘 $R^2$ 为 $o(1)$。两项光面荷本身都有统一绝对可和的二阶矩，
$$
 \sum_R R^2\big(
       |\langle\phi,H_{h_R}\psi\rangle|
       +|\langle\phi,H^{\rm opp}_{h_R}\psi\rangle|\big)<\infty .    \tag{4}
$$
因为 $h_R\ge0$，$\sum R^2 h_R(y)\le C y^2$，可用正型 Cauchy 和扩张窗稿 (4)。

接着处理 $V_R$。当 $x\ge0$ 用离左楔支撑的因果影响区的距离，当 $x<0$ 用右侧的距离。具体地，在 $x\ge0$ 和 $R\le|z|_\infty\le4R$，$(0,x,y)$ 到左支撑一处 $(s_0,x_0,y_0)$ 的零时因果圆盘的距离至少为
$$
 \frac{x^2-2xx_0+(y-y_0)^2+x_0^2-s_0^2}
          {\sqrt{(x-x_0)^2+(y-y_0)^2}+|s_0|}
           \ \ge\ c_K (x+\epsilon R^2).
$$
该处是对原支撑作 $B_\epsilon^*$ 共轭后的点。确实 $-x_0\gtrsim1/(K\epsilon)$，$x_0^2-s_0^2>0$，且分母至多 $C K/\epsilon$，$x^2+(y-y_0)^2\gtrsim R^2$。右侧对称。故可取
$$
             d=c_K (|x|+\epsilon R^2), \qquad c_K^{-1}\le C K^2
$$
使以 $z$ 为心半宽 $d$ 的整块真面乘法与选定一端的局域算子对易。

令 $\widehat U$ 为 $U=U_{ij}(z,r)$ 条件到这块真面的投影。给定整面后，在距 $z$ 为 $c d$ 处置半盒侧顶壁。$r\ll d$ 时应力壳对该壁的条件振幅至多 $C r^{-3}(r/d)^p$，由严格壁臂和共同实场赔率。故
$$
         \|U-\widehat U\|_\infty
                  \le C r^{-3}\min(1,(r/d)^p),\qquad p>1.
$$
于是 $x\ge0$ 与 $x<0$ 两边，分别有
$$
 E_\pi[U W_\epsilon]=
 \begin{cases}
     \langle U,Z_\epsilon\rangle,&x\ge0,\\
     \langle Z_\epsilon,U\rangle,&x<0
 \end{cases}
     +O\big(\|C\|\|J\|r^{-3}\min(1,(r/d)^p)\big).                 \tag{5}
$$
确实对实 $\widehat U$ 先把与之对易的一端移至另一槽，$C,J$ 也彼此对易。两处换回原 $U$ 均用上确界差。这里的 $\widehat U$ 只对每一处估计选取，不必联合选取所有片的版本。所用条件振幅先在原格有界柱测试上证明，按真面和片迹强传递得到两个预测之差的上确界界，再用固定缓冲内的有界应力壳逼近。

(5) 中两份真空配对代入 (3)，正是[扩张窗稿 (5)](wave.md)中允许半面硬切的情形，各至多 $C_K/R$。对误差积分用
$$
  \int_0^\infty r^{-2}\min(1,(r/d)^p)\,dr\le C_p/d.
$$
$|\partial_i\partial_j f_R|\le C/R^2$，故
$$
       |V_R|\le\frac{C_K}{R}
              \left(1+\log\left(1+\frac{C}{\theta}\right)\right).
                                                                    \tag{6}
$$
在 $0<c\le\theta\le K$，还有 $R V_R\to0$。确实此时 $d\ge c'_{K,c} R$。对 $r<\delta R$，(5) 的误差在乘 $R$ 后总量至多 $C_{K,c}\delta^{p-1}$，该式线性项按扩张窗稿 (5) 的积分证明至多 $C_K\delta^{1/4}$。对 $r>R/\delta$，直接用壳上确界给 $C\delta$。在剩余高度令 $r=Rr',z=Rz'$，用[有限零线段 (1)](line.md)的点态极限，壳上确界 $C(r')^{-3}$ 控制换元后的被积项。先支配收敛再撤 $\delta$，得证。

## 大于两侧支撑的环带

现在取 $\theta>K$，可使 $S=c_0 K/\epsilon\ll R$ 的零时方片含两支撑的全部零时因果圆盘并有余量，$c_0$ 为固定小数，按最初 $K$ 的选择即可。整份 $f_R$ 支撑与两端局域算子类空。实时间局域性给
$$
              T_R=\langle Z_\epsilon,T^M_{00}(f_R)\Omega\rangle .
$$
可先时间涂抹再在光滑向量上撤掉。由 $L_{f_R}\Omega=0$，该值正好等于 $-\langle Z_\epsilon,\mathcal U_{f_R}\Omega\rangle$。故这次在 (3) 全部位置、全部高度可减去**同一槽次序**的 $\langle Z_\epsilon,U_{ij}(z,r)\rangle$。这是实时间应力与欧氏真空势的相消，不能再对被减的波另付一次 (6)。

把 $U_{ij}(z,r)$ 投影到 $S$ 方片以外的真面即可与两端对易，该投影在差中精确消去。投影误差的上确界至多
$$
       C r^{-3}
          \begin{cases}
           (r/R)^p(S/R)^p,&r\le R,\\
           (S/r)^p,&r>R .
          \end{cases}                                              \tag{7}
$$
说明两臂的使用。固定方片外真面，改变方片内记录。若 $r\le cR$，在 $z$ 上方取半径 $c'R$ 的侧顶壁，应力壳对该壁的预测振幅有第一臂 $(r/R)^p$。壁与改动方片间的相对表误差有第二臂 $(S/R)^p$，因改动方片周围至半径 $c'R$ 的底面完整固定。两壁半盒取不交，给定第一侧顶壁后其内部预测与改动无关。对 $cR<r\le R$ 只需第二臂。$r>R$ 在改动处使用半径为 $c'r$ 的贴壁半盒即可。这些估计与[两壁臂](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)同样先在原格两种给定图样间作，再投影平均，最后传递预测差。以原格外片穷尽的统一误差由在更大尺度再取侧顶壁控制。由 (7) 先积 $r\,dr$ 再用 $\|\partial_i\partial_j f_R\|_1\le C$，得到
$$
        R^2|L_R|\le C_K\theta^{1-p}\qquad (\theta>K).                \tag{8}
$$
严格 $p>1$ 同时用在 (7) 的近高度可积性与此处的远环可和性。

## 三段求和

扣去 $\theta\le K$ 时的 (4) 后，其余二幂档的 $R^2$ 加权上界，在 $\theta\downarrow0$ 为 $C_K\theta(1+|\log\theta|)$，在 $\theta\to\infty$ 为 $C_K\theta^{1-p}$。这两部分可对整个平移的二幂表求和，一致舍去两端。任何固定中间区间只有有界多档。$\theta\le K$ 时的中间档在 $R\to\infty$ 已得小量。$\theta>K$ 的有界中间档也可在先前证明中将门槛临时增至该区间上端，仍使用扩张窗和有限零线段极限。光面项由 (4) 送掉。这就证明 (2) 两式。

最后取[高斯双楔向量](audit.md#同槽正测度的定量版本)的左表示置于第一槽，右表示置于第二槽。对参数 $s,t$ 的每一对，(2) 适用于对应的两个紧局域算子，第一式的常数按 $e^{N'(|s|+|t|)}$ 增长。两份 Gaussian 权即使有固定虚平移，亦足以作绝对可积上盖。故可先将各有界窗配对写为双积分，再对其应用 (2) 的支配收敛。有限复张成亦可逐项使用。回到同槽，每个 $f_R$ 非负且对 $|z|_\infty>2N$ 有
$$
              |z|^2\le C\sum_{R\ge N} R^2 f_R(z)
$$
对二幂 $N$ 成立，由分割望远镜和 $R\asymp|z|_\infty$。于是得到 (1)。

**尚缺。** 以上给双楔向量的无截断二次矩。要对[单磁角频率 (2)](../boost/spin.md)撤截断，还要将这种控制传给单磁波并核对从角坐标到动量条带时的二次权。即使撤掉截断，所需质量导数下界也仍需另证。
