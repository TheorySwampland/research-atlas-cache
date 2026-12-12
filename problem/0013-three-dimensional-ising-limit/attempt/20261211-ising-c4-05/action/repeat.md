# 随网移动的中间输入仍有纵带探测器公式

**ising-05，Lacia，候选证明。** 用[两次换元 (1)–(4)](relay.md)、本端[整面上盖 (6)–(7)](../sector/plane.md)、[纵向线性换元 (1)–(2)](../evolution/clock.md)以及 07 [角平均的应力式 (2)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#使用的光线公式)和相应前件。不需要中间输入在一枚固定菱形中有共同有界代表。以下取固定 $A_0$，简记 $w=w_{\delta,A_0}$，$p=p_{\delta,A_0}$，$M=\log(1/\delta)$，$L\gg M$。

## 结论

在 $d$ 适配标架写 $a=P\cdot d$、$k$ 为输出横动量、$m$ 为质量，外测度 $da\,dk/(2a)$。取光滑紧支窗 $P(a,m^2)$，$a$ 限在正紧段。取 $\omega(q)$ 支在正紧段，$\chi(k)$ 支在 $(0,\inf\operatorname{supp}\omega)$，$\|\chi\|_2=1$。置
$$
 \begin{gathered}
 q=(k^2+2az)^{1/2},\qquad t=(k-q)/a,\qquad
 H(z)=\chi(k)(a/q)^{1/2} P(a,m^2)\omega(q),\\
 \mathcal Y_p(v)=\frac1{\sqrt{2\pi}}
        \int e^{-ivz}H(z)\,p(a,q)\,dz .
 \end{gathered}
$$
只在 $z$ 的固定正紧段使用这些式子，其余处按测试为零延拓。$\mathcal Y_p$ 的总二次范数等于 $P(a,m^2)\omega(q)p(a,q)$ 的范数。存在固定有限枚应力 $A_j$，转移紧支在 $\Delta a>0,\Delta b<0$ 的类空区，及固定形状的乘子 $K_j(v)$，在 $v$ 上任意次幂快降，使任意固定 $D<\infty$ 满足
$$
 \boxed{\begin{gathered}
      G_j(v)=\sqrt L\,e^{iva} A_j(0,\sqrt2 v,0)w,\qquad
      \sum_j\|G_j\|_{L^2(dv)}\le C,\\
      \left\|\mathbf1_{|v|\le DM}
        \left(\mathcal Y_p-\sum_{j=0}^4 K_j* G_j\right)\right\|_{L^2(dv)}
                                  \longrightarrow0 .
 \end{gathered}}                                                     \tag{1}
$$
$A_j(0,x,y)$ 的三个参数为实验室坐标。取极限时 $A_0$ 固定，首行的上盖对充分小的 $\delta$ 可与 $A_0$ 无关，因入射能带、横带常数及范数上盖均可这样取。

## 只取真正的角平均

由[两次换元 (2)](relay.md)次行，在 $dz$ 二次范数中
$$
       H(z)p(a,q)
           =\sqrt L\, H(z) [H_{n_t,g}w]\,(a,k)+o(1).                \tag{2}
$$
先在共同紧 $t$ 段取二次范数，再用 $dt/dz=-1/q$ 逐 $a,k$ 换元，故没有对一个 $t$ 作动量谱片的迹。$\exp(itN)p$ 在 $(a,k)$ 恰为 $p(a,q)$。

为写出右侧，$T(n_t,n_t)=\sum_{j=0}^4t^j T_j$。取 $A_j$ 为 $T_j$ 作同一份类空转移窗的卷积。在 $H(z)$ 的输出谱和 $w$ 的输入谱之间，记输入为 $a_i,k_i,b_i$，则角公式只读
$$
 \begin{aligned}
        \Delta b-t\Delta k+t^2\Delta a/2&=0,\\
        \Delta k-t\Delta a&=q-k_i+t a_i .
 \end{aligned}
$$
此时 $-\Delta b=z+t k_i-t^2 a_i/2$，而 $|k_i|\le C/L$、$a_i\le A_0/L^2$。故全部所需转移落在 $\Delta a>0,\Delta b<0$ 的固定紧盒，取光滑 Gevrey 窗在其邻域恒一，稍加宽后仍严格类空。取法允许在[位置比较 (1)](../sector/comparison.md)中使用。沿 $d$ 方向的额外涂抹可取 Fourier 变换在所需 $\Delta a$ 段恒一，$t$ 乘一枚在所需段恒一的紧窗。

写 $A_j(v')$ 表平移到 $(u,v,y)=(0,v',0)$，把 $H_{n_t,g}$ 依其角平均展开，(2) 的主项成为
$$
 \sqrt L\sum_j\int
    H(z)t^j\, e^{iv'z}
    \widehat g(q-k_i+t a_i)
             e^{iv'(t k_i-t^2a_i/2)}
               [A_j(v')w]\,dv' .                                  \tag{3}
$$
含 $a_i,k_i$ 的系数按输入谱读取，含 $a,k$ 的按输出谱读取，$\widehat g$ 使用 $\int g(y)e^{-iqy}dy$。固定的整体常数随光线积分归一并入 $A_j$。事实上角上真空线的点 $v'n_t+y(e_\perp+t d)$ 使平移相位为
$v'(\Delta b-t\Delta k+t^2\Delta a/2)-y(\Delta k-t\Delta a)$，即给所写符号。

说明 (3) 的分布意义。与 $z$ 的光滑紧支外测试及输出向量配对，先按 $z=-tk+at^2/2$ 换回 $t$，测试和 Jacobian 在共同谱盒上均光滑。用固定加宽盒的分块及 Fourier 级数可拆成可和的角测试与输出谱乘子的乘积，任意固定有限阶半范数均可要求可和。逐项应用 07 角平均公式。每个角窗支撑可局限到使 $q>0$、$\Delta a>0$、$\Delta b<0$ 留正余量的小盒，故可先加入所选转移窗。也可在 $(a,k,t)$ 乘一枚等于一的小支撑辅助截断后再拆项。在 (3) 一侧，先对 $v'$ 作光滑紧截断，移入输出和输入谱乘子后再作 $t$ 或 $z$ 积分。配对测试的 $v'$ 远尾可按下面的分部估计去掉，因 $q$ 离零。上述操作只使用紧谱上光滑分离系数的绝对可和展开，无须假设应力在动量谱上有普通函数核。

## 小入射横动量的误差

有
$$
    A_j(v')=e^{iv'a} A_j(0,\sqrt2 v',0)e^{-iv'a}.
$$
令 $\kappa=L k_i,\ \alpha=L^2 a_i$，取其所在固定矩形的加宽光滑截断，在矩形内把截断当一。对 (3) 作 $z$ 的 Fourier 变换后，右槽依赖全在
$$
  B_L(v,v')=\frac1{\sqrt{2\pi}}\int
       H(z)t^j\widehat g(q-\kappa/L+t\alpha/L^2)
       \exp\left(i(v'-v)z+
             iv'\left(t\kappa/L-(1+t^2/2)\alpha/L^2\right)\right)dz.
                                                                    \tag{4}
$$
去掉所有 $1/L$ 项即是 $K_j(v-v')$。以下上盖对 $\alpha,\kappa$ 至任意固定阶导数都成立，去掉 $1/L$ 后的项也乘同一输入截断。

* 若 $|v|\le DM$、$|v'|\le 2DM+2$，对 $e^{i(v'-v)z}$ 分部，差核由
  $C_N(1+M)L^{-1}(1+|v-v'|)^{-N}$ 上盖，因为每枚固定阶导数打在其余因子上只付 $O(1+|v'|/L)$ 的固定幂，差至少有一次小因子。
* 若 $|v|\le DM$、$|v'|>2DM+2$，全部相位关于 $z$ 的导数绝对值至少为 $c|v'|$。更高阶导数至多为 $C_n |v'|$。先取任意固定次数的输入参数微分，再将分部次数增加相应步数，得
  $C_N(1+|v'|)^{-N}$。极限核也满足此式。

在加宽矩形把 (4) 的差对 $\alpha,\kappa$ 展开为 Fourier 级数，系数的输出谱乘子范数由以上核界再乘 $C(1+|n|)^{-4}$ 控制，$n\in\mathbb Z^2$。每项在右槽只给 $w$ 乘一份固定的输入谱相位，范数和带宽不变，故
$$
       \left\|\sqrt L\, A_j(0,\sqrt2\,\cdot,0)\,w_n\right\|_{L^2}
                                                     \le C .
$$
这是[整面上盖与窄横带 (6)–(7)](../sector/plane.md#全面与横向窄带)对宽度 $C/L$ 的应用，不要求 $w_n$ 为固定源的像。对角附近用可积卷积上盖，远尾用平方可积核上盖，误差至多 $C(1+M)/L+O_N(M^{-N})$，再对 $n$ 求和。结合 (2) 即证 (1)。步骤中首行的二次上盖也已证明。

[实时间检验](pulse.md)将此公式用于较远的角频。
