# 双磁左端在自旋质量边界以内的奇偶抵消

本端 ising-03，Lacia。取任一实际切线，用 02 [双磁端点 (1)–(4)](../../20261211-ising-c4-02-entropy/front/mode.md)、[窄层 (1)–(4)](../../20261211-ising-c4-02-entropy/front/thin.md)、[固定测试 (1)、(4)–(6)](../../20261211-ising-c4-02-entropy/front/fixed.md)及其上游作为候选前提。与 02 [自旋质量边界 (1)](../../20261211-ising-c4-02-entropy/glide/edge.md)和 07 [换轴角速度 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/aperture.md)同用换轴及线段支撑。这里另外使用交换两磁点的反射，并作短长度配对。仅限下述有号读数，**没有**证明边界以内的无号读数消失。

## 量词

用 $I<J$ 两个相隔正距的有界横窗及 $\eta\in C_c^\infty(I\times J)$。记 $r=z-y$，$\ell=Y-y$，$0<r_-\le r\le r_+$ 于其支撑。置
$$
 \begin{aligned}
   b_{\eta,H}(k)&=\int e^{-ik\ell} H(\ell)
                \eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz,\qquad
                          b_\eta=b_{\eta,1},\\
   A&=2S/M,\qquad d_R=M^2/(M^2+R^2),\qquad B_R=A d_R,\qquad
                 D_R=(1+M^2/R^2)^{1/2}.
 \end{aligned}
$$
$S$ 为有号静止自旋，$M>0$。取任意 $0<\alpha<1/2$，$\delta=R^{-\alpha}$，$R\ge2$。选 $1<\sigma<2$ 使 $\alpha<(1-\alpha)/\sigma$。取实 Gevrey $\sigma$ 紧窗 $\chi$ 支在 $(-1,1)$，零附近为一，记
$$
      b_R^{\rm L}=b_{\eta,\chi(\,\cdot\,/\delta)}(0).
$$
令 $V_R$ 满足上述固定测试稿中的短长度条件。即 $\|D_R V_R\|\lesssim\sqrt R$，且对每个 $\epsilon>0$，可在同一图中以任意逆幂小的误差替换为支在 $\Lambda\le R^{-1+\epsilon}$ 的向量。例子包括 $R^2\kappa Z_R/2$ 和 $R^2 G(g)Z_R$，$g$ 为固定离零实光滑紧窗。

先取一族纯谱乘子 $p_R=p_R(B_R,d_R)$，在两自变量的实平面有共同紧支，且在共同支撑上
$$
         B_R\ge c,\qquad d_R\ge c,\qquad c\le A\le C
$$
对固定 $0<c<C$ 成立。此处 $A=B_R/d_R$，只在 $d_R$ 离零部分使用。乘子光滑，所有固定阶导数满足 $\|\partial^j p_R\|_\infty\le C_j R^{\alpha j}$，包括零阶。在这些带内 $M\gtrsim R$。若对全部 $r$ 于 $\eta$ 支撑及全部 $A$ 于乘子支撑有
$$
                           A\le r-4\delta ,
$$
则对每个 $N>0$，
$$
       \boxed{\qquad
        \langle (-1)^S b_R^{\rm L},\ p_R V_R\rangle=O_N(R^{-N}) .
          \qquad}                                                  \tag{1}
$$
若条件换为 $A\ge r+4\delta$，更有
$$
       \boxed{\qquad
              \|D_R^{-1}\bar p_R b_R^{\rm L}\|=O_N(R^{-N}) .
          \qquad}                                                  \tag{2}
$$
因此在 (1) 的带中，偶自旋和奇自旋的两份交叉配对相等到任意逆幂误差。没有把交叉配对当成正测度。下文还允许 $\eta$ 乘任意依赖 $R$ 的有界位置测试，常数只收取其一致上盖。

## 反射和线段位移

按 [02 偶自旋稿](../../20261211-ising-c4-02-entropy/front/even.md#去掉端点窗)，空间反射 $\mathfrak r$ 将一对点反射再平移 $y+z$，交换两枚类空磁点后仍是原来一对。因此
$$
           \mathfrak r b_\eta(q)=b_{e^{-iqr}\eta}(-q).
$$
确实 $Y$ 变为 $y+z-Y$，$\ell$ 变为 $r-\ell$。可先在正质量紧带读点核，再对测试积分，或先用横移相位在 $k=q$ 读上式。由换轴不变和整数自旋，
$$
       (-1)^S b_\eta(q)
          =e^{2iS\arctan(q/M)} b_{e^{-iqr}\eta}(-q).               \tag{3}
$$
取约定 $\chi(\ell/\delta)=\int\psi_\delta(q)e^{-iq\ell}dq$，则
$|\psi_\delta(q)|\le C\delta\exp[-c(\delta|q|)^{1/\sigma}]$。
按[端点上盖 (4)](../../20261211-ising-c4-02-entropy/front/mode.md#负阶向量与定点取值)及线段支撑，
$$
          \|D_R^{-1} b_{e^{-iqr}\eta}(-q)\|
                 \le C\|\eta\|_2(R+|q|)^\theta,\qquad
                                  \theta=2\beta-1<1/2 .
$$
这里只需 $\eta$ 的二次范数，因为端点波的输入是 $\exp(-iqy-iqr)\eta$。

选取
$$
       \alpha<\gamma<\nu<\min(1/2,(1-\alpha)/\sigma) .
$$
在 (3) 积 $\psi_\delta(q)dq$ 时，$|q|>R^\gamma$ 给任意逆幂小的误差。余下部分，在所取谱带上使用
$$
  e^{2iS\arctan(q/M)}
       =e^{iqA}\left[
               \sum_{m=0}^{L-1} M^{-2m} P_m(A,q)
                         +O_L(M^{-2L}(1+|q|)^{3L})\right],          \tag{4}
$$
$P_0=1$，各 $P_m$ 为固定多项式。按 07 角速度稿 (4)，对实 $0\le x\le1/M^2$ 将
$\exp(iA\sum_{j\ge1}(-1)^j q^{2j+1}x^j/(2j+1))$
在零处作 Taylor 展开即可。因 $3\gamma<2$，取 $L$ 足够大可使总误差优于所需任一逆幂，配 $D_R V_R$ 的 $\sqrt R$ 也可支付。各有限项可以恢复全部 $q$ 积分。

对每一项，$q$ 的幂对应于 $\chi(\,\cdot\,/\delta)$ 的固定阶导数，合成的自变量为
$$
                                r-A-\ell .
$$
此处含 $A$ 的写法按谱乘子理解。具体在任一有界质量带将 $\chi^{(j)}((r-A-\ell)/\delta)$ 视作随 $A$ 光滑的一族双磁测试，外面另有 $\delta^{-j}$。可先在 $A$ 上取光滑紧截断再作 Fourier 级数，系数对应位置测试，对每个固定 $R$ 在图对偶中绝对可和。也可直接用 (4) 的 $q$ 积分。因此只要对每个固定 $A$，截断前后测试在 $\ell\in[0,r]$ 的邻域一致，就会给同一向量。为处理几乎处处的口径，可先把乘子的 $A$ 支撑略扩大，保留严格余量。两测试的差作为 $A$ 的光滑紧支向量函数恒零，故其全体 Fourier 系数均为零。

当 $A\ge r+4\delta$ 时，所有这些项都为零。去掉酉因子 $(-1)^S$ 即得 (2)。当 $A\le r-4\delta$ 时，所有这些项都限于
$$
                        3\delta\le\ell\le r-c/2
$$
其中 $R$ 充分大。故可在每项的原 $b_{e^{-iqr}\eta}(-q)$ 上插一枚固定形状的内部窗
$$
             H_R(r,\ell)=\big(1-\omega(\ell/\delta)\big)
                                          \varphi(r-\ell).
$$
这里 $\omega$ 是 Gevrey $\sigma$，在 $[-1,1]$ 为一，支在 $(-2,2)$。$\varphi$ 是 Gevrey $\sigma$ 紧窗，在 $[c/2,r_+]$ 为一，支在 $(c/4,2r_++1)$。为简化常数，可先把 $c$ 缩小至 $c<r_-/4$。这样 $\varphi(r-\ell)=1$ 于小端截断上。在插窗之后再将 $|q|>R^\gamma$ 部分删去，误差任意逆幂，所需范数的多项式上盖见下节。

## 内部窗的传播

写 $u=b_{e^{-iqr}\eta,H_R}(-q)$，这里下标允许刚才的 $r$ 依赖。在 $|q|\le R^\gamma$ 上有
$$
 \begin{gathered}
          \|D_R^{-1}u\|\le C R^{C_0}\|\eta\|_2,\\
       \|\mathbf1_{\{M\le T,\ |S|\ge j\}}u\|
              \le C\|\eta\|_2\exp[-c'(\delta j)^{1/\sigma}]
                  \qquad (T\ge R,\ j\ge C_1 T).
 \end{gathered}                                                     \tag{5}
$$
确实 $H_R$ 可在原支撑上写成固定的 $\varphi(r-\ell)$ 减 $\omega(\ell/\delta)$。第一项作 $\varphi$ 的一维 Fourier 展开，$\eta$ 只多乘 $r$ 相位。第二项作宽度 $\delta$ 的展开。应用[窄层稿 (4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)于原波，在其小圆盘内有 $O(e^{-c'j})$ 上盖。其余实频至少为 $c'j$，因 $|q|=o(R)$，用上述 Gevrey Fourier 尾及原波多项式界。多项式由略减指数常数吸收，因为 $\delta j\gtrsim R^{1-\alpha}$。这也给全部 $q$ 上第一行右侧再乘 $(1+|q|)^{C_0}$ 的版本。原小圆盘上盖只需输入测试的二次范数，见该处 (3) 的整函数估计。

在内部坐标取 02 固定测试稿的 $X_0=G(a^2)$，$a(x)=x$ 于所需紧段、$|a(x)|\le|x|$。端点乘子式给 $X_0=\ell(r-\ell)$，故 $u$ 支在 $\sqrt{X_0}\ge c_2\sqrt\delta$，按图对偶解释。对每一固定 $R$，$H_R$ 是 $r,\ell$ 的光滑测试，可用 Fourier 展开传递端点替换。对有限阶 $J^j$ 的支撑论证用[固定稿 (5)](../../20261211-ising-c4-02-entropy/front/fixed.md#传播及-j-的正整数次幂)，$J=MS$。具体，若偶 Schwartz 质量乘子的余弦时间核支在 $|t|\le c_3 R\sqrt\delta$，自变量为 $M/R$，则该乘子作用于 $u$ 后再作用任意有限阶 $J^j$，结果和 $\Lambda<c_2\sqrt\delta/2$ 分离。由 (5) 这些波在所需的各个固定幂域，故可用 02 原稿的读数乘子及转动链式法则判断支撑。

(4) 的各有限项只须处理作用于 $u$ 的谱乘子
$$
           \bar p_R(B_R,d_R)e^{iqA} A^a M^{-2m}
$$
及其普通常数倍，$q$ 的固定幂在积分中至多付固定多项式。在乘子支撑有 $A=B_R/d_R$、$M^{-2}=R^{-2}(1-d_R)/d_R$。故将上述乘子视作实变量 $b,d$ 的函数，各阶 $j$ 导数由 $C_j R^{\gamma j}$ 控制，支在固定矩形内。设 $n=\lfloor R^\nu\rfloor$，在 $[-d_*,d_*]\times[0,1]$ 上作张量 Chebyshev 逼近，每变量至多 $n$ 次，误差任意逆幂，幂系数绝对和至多 $e^{C(n+1)}$。具体分别以余弦参数代入两区间，求二维 Fourier 级数，固定阶分部后尾部由 $C_j n^2(R^\gamma/n)^j$ 控制，次数可依目标精度选择。幂系数用 Chebyshev 的递推上盖即可。

取 $d_*$ 充分大。对 $M\le R$ 或 $T/2<M\le T,\ T=2^lR,\ l\ge1$，有 $|B_R|\le4|S|/T$。在 $|B_R|>d_*$ 的谱上按 $|S|\sim j$ 的二倍段用 (5)。因 $\nu<(1-\alpha)/\sigma$，其指数上盖吸收 $e^{C(n+1)}(1+4j/T)^n$，再对 $j,T$ 求和仍优于任意逆幂。故以此多项式作用在 $u$ 上逼近原乘子在 $D_R^{-1}$ 图有效。

对多项式每项 $B_R^j d_R^k$ 展开 $d_R=1-D_R^{-2}$，只余
$$
                   (2J/R^2)^j (1+M^2/R^2)^{-j-i},
                                    \qquad 0\le i\le k .
$$
另付的绝对系数和至多 $2^n$。对 $j+i\ge1$，按[固定稿 (6)](../../20261211-ising-c4-02-entropy/front/fixed.md#在增长的多项式阶数内截断传播半径)将质量乘子的时间核截在 $|t|\le c_3 R\sqrt\delta$，在 $D_R^{-1}$ 图作用于 $u$ 的误差至多
$$
           C\|\eta\|_2 R^{C_0}
              \exp[-c'R\sqrt\delta+C(n+1)\log(2+n)] .
$$
这里用 (5) 及紧 $B_R$ 带给 $\|D_R^{-1} B_R^j u\|\le C\|\eta\|_2 R^{C_0}e^{C(n+1)}$。因 $\nu<(1-\alpha)/\sigma<1-\alpha/2$，全部系数费用均可吸收。截短部分按上述支撑判据与短长度波的配对为零，$j=i=0$ 时直接用支撑。短长度替代只在最初的有界乘子上做一次，故任意逆幂误差不乘指数系数。这就证明 (1)。

## 对固定远离临界面的读数

若 $p_R$ 的支撑和 $\eta$ 的间距支撑固定相距正数，且前者的 $A$ 更小，则 (1) 给出
$$
 \left\langle\mathbf1_{\{S\ {\rm even}\}} b_R^{\rm L},p_R V_R\right\rangle
    =\left\langle\mathbf1_{\{S\ {\rm odd}\}} b_R^{\rm L},p_R V_R\right\rangle
                            +O_N(R^{-N}) .
$$
其中任一侧是去掉奇偶限制后读数的一半，加同阶误差。在无号配对中，$b_R^{\rm L}$ 换成 02 固定稿的二阶 Gevrey 小端窗 $b_{\rm L}$ 或者整个 $b_\eta(0)$ 减去同类右端，误差也为任意逆幂。确实窗差支在离两端至少 $c'\delta$ 的内部，直接用 (5) 后的传播证明即可。固定 Gevrey 窗在 (5) 的尾界多一项 $C\exp(-c'\sqrt j)$，仍足够，因为 $\nu<1/2$。带奇偶号时未作这种更换，固定左端窗在反射后会探及距 $A=r$ 一个固定宽度的区域。

**尚缺**　有号读数没有正性。即使奇偶完全相抵，两份读数仍可相同且非零。$|A-r|\lesssim\delta$ 的边界带也没有被消去，参见 02 的[显式二粒子检验](../../20261211-ising-c4-02-entropy/glide/threshold.md)。
