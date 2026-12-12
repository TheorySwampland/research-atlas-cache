# 穿过零面的光向应力分量

取任一实际磁切线，采用 08 [应力点型及实时间网 (1)–(4)][stress]、05 [锐时恒等式 (3)][limit]、[势的高度积分 (1)、(7)–(8)][potential]及本端[点壳与导数 (1)–(2)][point]的候选输入。下文先证一份与光线响应无关的能带估计。时空记号为 $2du\,dv-dy^2$、平移相位 $au+bv-ky$，$D=(a+b)/\sqrt2$，$E=1+D$。

## 薄层

设 $0<r\le1$，$F_r$ 光滑，支在 $|u|\lesssim r,\ |v|+|y|\lesssim1$，在 $r\partial_u,\partial_v,\partial_y$ 下有共同半范数。对任意 $\eta>0$，自然数 $l$，存在有限 $m,C$ 使
$$
 \boxed{\quad
     \|(1+ra)^l(1+b)^l T_{vv}(F_r)\mathbf1_{D\le L}\|
              \le C(1+L)^m r^{3/4-\eta},\qquad L\ge1 .
       \quad}                                                       \tag{1}
$$
常数只用有限个上述半范数。在平移到任意固定中心的坐标中有同一估计。这里的 $v$ 是应力的两个协变指标。不能把该结论直接换成 $T_{00}$。

## 去掉锐时势的大高度

在普通惯性系中取 $H\ge2$，两槽能量 $\le C_0 H$ 且第一空间动量转移必在 $c_0 H\le |p'_1-p_1|\le C_0 H$。这表示一对谱投影的支撑有此性质。$f$ 为空间 Schwartz 窗，$c_j(f)=\sum_{i,k=1}^2\|\partial_i\partial_k f\|_j$。两槽间的锐时型满足
$$
 \boxed{\quad
     \|P' T_{00}(0,f)P\|
          \le C_\epsilon\big(H\|f\|_\infty
                     +H^\epsilon c_2(f)+H^{-2}c_1(f)\big) ,
                  \qquad 0<\epsilon<1 .
       \quad}                                                       \tag{2}
$$
任一实时间都可用。由锐时恒等式，真面梯度项直接用第一项。势项用 05 [势稿 (8)][potential]。令 $\delta=H^{-1+\epsilon}$，高度 $0<t<\delta$ 那一段用该稿 (7) 的积分及极化，上盖为 $C c_2(f)(\delta H+\sqrt{\delta H})$。

对 $t\ge\delta$，在 $\partial_i\partial_k f$ 上插空间 Fourier 窗 $\chi(p_1/H)$，$\chi$ 光滑紧支于离零正距处，在上述转移带及相反带邻域为一。按空间平移协变，夹取这两槽不变。对任一整数 $N$，用 $(i\xi)^{-N}\chi(\xi)$ 的反变换，得到 $H^{-N}\partial_1^N$ 作用在一份一次范数至多 $C_N c_1(f)$ 的窗上。分部给壳，点壳导数的上确界至多 $C_N t^{-3-N}$。故在极化的二次空间上，这一段的上盖为
$$
      C_N c_1(f) H^{-N}\int_\delta^\infty t^{-2-N}\,dt
                    \le C_N c_1(f) H^{1-(N+1)\epsilon}.
$$
选定 $N$ 得 (2)。所用的空间卷积可先在紧窗测试上按平移积分，壳的逐点上盖给出绝对收敛。其余 Schwartz 窗由截断得到。这里没有把高度上移写成乘法算子的实时间演化。

## 使纵向转移与普通能量同阶

在右槽先取 $D\le L$，左槽取 $A\le a\le2A,\ b\le B$，$B\ge 4(1+L)$。记 $H=\sqrt A$。在 $A\ge C B$ 且 $C$ 足够大时，
$$
  \boxed{\quad
   \|\mathbf1_{\{A\le a\le2A,\, b\le B\}} T_{vv}(F_r)
                                      \mathbf1_{D\le L}\|
     \le C_{N,\epsilon} (1+B)^{m_0} r H^{1/2+\epsilon}(1+rA)^{-N} .
       \quad}                                                       \tag{3}
$$
先在 $u$ 转移插入光滑带窗，等于一于 $[A/2,3A]$，支在 $[A/4,4A]$，符号按 Fourier 约定选取。卷积后的测试 $G$ 满足
$$
    |\partial_u^j\partial_v^k\partial_y^p G|
     \le C_{M,N,j,k,p}\,r A^{1+j}(1+rA)^{-N}
                               (1+A|u|)^{-M}\mathbf1_{|v|+|y|\le C_1}.
                                                                    \tag{4}
$$
当 $rA\le1$ 用测试一次范数和带核快降，大于一时先按 $Au$ 变量作 Fourier 分部，额外的 $M$ 次衰减可预付。$v,y$ 支撑不变。

作变换 $(u,v,y)\mapsto(h u,h^{-1}v,y)$，$h=\sqrt{A/(C_*B)}$，$C_*$ 充分大固定。搬运后的两槽中 $a'=a/h,\ b'=h b$。两槽普通能量至多 $C\sqrt B H$，且 $\Delta a'\ge\sqrt{C_*B}H/2,\ |\Delta b'|\le 2\sqrt{B/C_*}H$。因此在随后任何一个固定的有界纵向推进下，普通纵空间转移仍离零达 $c\sqrt B H$。此处 $C_*$ 可在有限组推进选好之后取。主动搬运 $T_{vv}$ 多出 $h^{-2}$，Jacobian 为一。用纵向平面内三个不同的固定类时单位矢量的平方线性表示 $v\otimes v$，在每个相应标架读 $T_{00}$。于是可用 (2)，其中能量尺度改成 $\sqrt B H$。

记每个标架中的标量测试在时刻 $t$ 为 $f_t$，尚未计 $h^{-2}$。由 (4)，吸收 $B$ 的固定幂后，$t$ 及纵空间方向宽均为 $H^{-1}$，横宽为一。具体有
$$
 \begin{aligned}
   \int\|f_t\|_\infty\,dt &\le C_B r H(1+rA)^{-N},\\
   \int c_j(f_t)\,dt &\le C_B r H^{3-1/j}(1+rA)^{-N},
                                                  \qquad j=1,2 .
 \end{aligned}                                                       \tag{5}
$$
这里 $C_B\le C(1+B)^{m_0}$，因宽度倍率、归一导数及固定次数的位置权都至多付 $B$ 的幂。将 (5) 代入 (2) 并乘 $h^{-2}=C_*B/H^2$，真面梯度项只付 $O_B(r)$，势的小高度项给 (3)。用到的 $m_0$ 可在任意 $v$ 方向导数阶数之前取定，因为 (4) 对 $\partial_v^k F_r$ 只改变原始常数。

高 $b$ 的和也可取。对 $b_{\rm out}\asymp B\ge 8(1+L)$，由 $v$ 分部把测试换成 $\partial_v^jF_r$，另乘 $O_j(B^{-j})$。这是在两槽差上取光滑带窗后除以 $(i\Delta b)^j$ 的平移平均，代价按逆变换一次范数计。若 $a_{\rm out}\le C B$，用 08 点型的普通能带界，直接付 $C r(1+B)^m$，仍可作上述 $v$ 分部。其余 $A$ 按二幂求和，取 $N>l+2$，得到 $C_B r^{3/4-\epsilon/2}$，再取足够大的 $j$ 求和所有 $b$ 带。取 $\epsilon<2\eta$ 得 (1)。

## 相反调制的类空交换

另采用[倾楔 (1)–(4)](tilted.md)、t16x [无消矩的间隙 (1)](../../20261211-ising-kac-fold/mirror/gap.md)及[类空配对 (1)–(3)](spacelike.md)的前提，$K=q=R$，固定实密度 $\chi$ 支在 $(1,\infty)$ 的紧段，纵窗取 $\delta_0$。$A^\sigma_q(f)$ 可取[相反调制](beat.md)的实余弦支或正弦支。设紧支实光滑 $F$ 与 $(0,0,\operatorname{supp} f)$ 严格类空。则有某个 $\nu>0$ 和整数 $m$ 使
$$
 \boxed{\quad
       \|E^{-m}[A^\sigma_q(f),T_{vv}(F)]E^{-m}\|
                                  \le C_{F,f,\chi} q^{-\nu}.
       \quad}                                                       \tag{6}
$$
可取任意 $\nu<\min(1/20,3/4-\beta)$。证明沿用类空配对稿中 $u$ 的分片至 $r=q^{-1}$。在任意一枚严格内含相应倾楔的小片上，08 的应力从属及光滑图界使[倾楔局域性 (2)](tilted.md#结论)可用，见 07 [条带稿输入 3][strip]的局部闭算子截断。两槽先限 $E\le q^\omega$。用 (1) 把作用后的输出截到 $a\le q^{3/2}$、$b\le q^{2\omega}$，误差任意逆幂。前者用 $r q^{3/2}\gtrsim q^{1/2}$，后者直接在有差距的带上用 $v$ 分部，原始低带幂不随分部次数改变。在 $u$ 离零的各档，取相应倾角 $|s|\lesssim 1/r$，两侧替换和换角成本分别按
$$
          C q^{m_1\omega} r^{3/4-\eta}
                   (q^{-\gamma}+q^{\beta-1}/r),
                        \qquad 0<\gamma<1/20
$$
计。中间档直接估计两种次序，代价 $C q^{m_1\omega+\beta-3/4+\eta}$。求和后先选 $\gamma,\eta$，再选 $\omega$。两槽之外的高能尾用未分片型的粗图，证 (6)。各项只用固定有限阶半范数，因此同[全阶稿 (4)–(5)](power.md)一样可以按小幂收窄密度，损失任意小的预定幂。

这个估计给出一枚固定光向应力分量的交换。任意多个同向应力与磁窗的固定乘积可按图展开。对于纵向相反的应力，换标架后 $h^{-2}$ 变为 $h^2$，以上幂不足。没有由此推出所有分量的交换。

[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[point]: ../local/point.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
[potential]: ../../20261211-ising-c4-05/boost/potential.md
[strip]: ../../20261211-ising-c4-07-radial-comparison/bending/strip.md
