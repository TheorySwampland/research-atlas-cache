# 伸缩修正的物理短时接触矩阵

**条件定理。** 依[单环传递 (1)–(10)](transport.md)、[正高度层 (1)–(6)](layer.md)、[物理能量换元](../mirror/band.md)、[标记交织](../mirror/domain.md)、07 [正传递](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)，以及 05 [混合接触 (1)–(6)](../../20261211-ising-c4-05/regression/contact.md)、[磁两腿 (3)](../../20261211-ising-c4-05/regression/expansion.md)，沿用各稿上游。任取一条实际归一切线 $X$，$P_t=e^{-tA}$，$S_t=e^{-tK}$ 为标记半群，$D^*D=A$，$S_tD=DP_t$。简记
$$
      a_X(t)=2\pi\int_0^t r g_X(r)^2\,dr\asymp t^2 g_X(t)^2,
      \qquad B_t=I-P_t .
$$

## 结论

记 $h(X)$ 为 05 混合接触中的有界数。存在一致有界的实数 $k_2(X)$ 和一致 $\gamma>0$，令 $R_1=\xi,R_2=V$，则对固定实光滑紧支窗 $f,l$，
$$
 \boxed{\qquad
 \frac{\langle R_i(f), B_t R_j(l)\rangle}{a_X(t)}
       =\begin{pmatrix}1&h(X_{[t]})\\h(X_{[t]})&k_2(X_{[t]})\end{pmatrix}_{ij}
                       \int f l+O_{f,l}(t^\gamma)
         \qquad (0<t\le1) .
 \qquad}                                                        \tag{1}
$$
其中 $k_2(X)\ge h(X)^2$。对全部 Schwartz 窗及所有 $t>0$，
$$
      \|B_t^{1/2}V(f)\|\le C\,t g_X(t)\|f\|_{L^2(d^2x)} .            \tag{2}
$$
若某一实际切线上 $k_2(X)=h(X)^2$，则在其全部伸缩轨道上仍有此等式，并且 $h$ 恒定。在这种情形下，取 $\lambda=h(X)$，有
$$
 \|B_t^{1/2}(V(f)-\lambda\xi(f))\|^2\le C_f t^\gamma a_X(t)
                      \quad(0<t\le1) .                            \tag{3}
$$
若 $X$ 已有尺度律，维数为 $\Delta$，则 $h=\Delta$ 且 $k_2=\Delta^2$。暂不作反向断言。

用 $v_X(p)=1+\frac12(p\cdot\nabla)\log c_X(p)$ 表示[磁线性投影](spectrum.md)的乘子，$N(f)=V(f)-\xi(v_X(D_{\rm hor})f)$，$D_{\rm hor}$ 仅指水平 Fourier 变量。对任何 $\widehat f$ 光滑紧支避零的实窗，有
$$
 \boxed{\quad
 \frac{\langle N(f),B_tN(f)\rangle}{a_X(t)}
   =\big[k_2(Y)-h(Y)^2\big]\|f\|_2^2
       +\|(v_X(D_{\rm hor})-h(Y))f\|_2^2 + O_f(t^\gamma),
                               \qquad Y=X_{[t]} .
 \quad}                                                          \tag{4}
$$
式 (4) 中确定性窗的二次范数取面积。两项各非负，第一项是标量，第二项来自磁线性投影。作为 (1) 的推论，也可以把 (4) 的 $f$ 放宽到固定 Schwartz 窗，这时误差只要求 $o_f(1)$。

## 从单环到短时上盖

写 $g=g_X$。以[逐槽稿](velocity.md)的二幂环带写 $V(f)=\sum_d V_d(f)$，$\alpha>1/2,\ \beta<3/4$ 为磁滑动幂。单环传递 (1) 与[单环 (2)](annulus.md)给
$$
 \|B_t^{1/2}V_d(f)\|\le C\min(d g(d),\sqrt{td}\,g(d))\|f\|_2 .
                                                                    \tag{5}
$$
这里用 $1-e^{-ta}\le\min(1,ta)$。相对 $t g(t)$，在 $d\le t$ 处由 $(d/t)^{1-\beta}$ 上盖，在 $d>t$ 处由 $(t/d)^{\alpha-1/2}$ 上盖。两端均可求和，得 (2)。同样的上盖对 $\xi$ 由磁两腿的非负核差给出，因而对 $N$ 亦成立。$B_t^{1/2}V$ 对面积窗的延拓不预设 $V$ 本身以面积范数有界。

以下证 $B_1^{1/2}V$ 的水平谱密度在零点有一致 Hölder 估计。按平移交织及 (2)，二次型由一个实非负、有界的乘子 $m_X(p)$ 给出，谱元取 $d^2p/(2\pi)^2$。考虑参数为二幂的 $L\gg1$，只留 $L^{-1}\le d\le L$，由 (5) 去掉各尾的算子范数误差为 $O(L^{-\delta})$，$\delta=\min(1-\beta,\alpha-1/2)>0$。再将保留各档改到按本档计的应力高度 $l_*=l_0 L^{-2}$，记新向量为 $H_{d,l_*}(f)$。在 $d$ 单位中，它是[正高度层](layer.md)的 $H_{l_*}$ 乘磁单位，窗按同一比例换元。由[单环传递 (10) 后](transport.md)，
$$
 \|B_1^{1/2}(V_d(f)-H_{d,l_*}(f))\|
      \le C\sqrt d\,g(d)\ l_*(1+|\log l_*|)\|f\|_2 .
$$
故各档误差之和也为 $O(L^{-\delta})\|f\|_2$，因小档 $\sqrt d\,g(d)\lesssim L^{\beta-1/2}$。记新算子的平方型乘子为 $m_{X,L}$，则
$$
                  \|m_{X,L}-m_X\|_\infty\le C L^{-\delta}.         \tag{6}
$$

## 正高度近似的交叉配对

固定一枚非负光滑概率窗 $\psi$，支于充分小的圆盘。写 $\psi_d(x)=d^{-2}\psi(x/d)$。取参考磁平均 $F_d$ 为高度 $d/2$、半径 $d/16$ 的光滑正磁概率窗除以 $g(d)$，在 $d$ 单位下与[正高度层](layer.md)的正参考一致。令
$$
         w_d=H_{d,l_*}(\psi_d),\qquad b_d=D u_{F_d}>0 .
$$
二者的平移同时按支撑移动。对每个固定整数 $n\ge2$，有
$$
      D w_d=g(d)b_d Z_d,\qquad
          E\int |Z_d|^n b_d^2\,dM
                        \le C_n d^{-1} l_*^{-C_n}.                 \tag{7}
$$
这里取共同参考定义 $M$。确实先用 $F_d$ 作梯度参考，二次标记就变为 $b_d^2 M$。此测度在 $d$ 单位下是单位参考标记乘 $d^{-1}$，物理梯度的**比值**没有额外尺度因子。于是只需证明 $d=1$ 时的式子。用[正高度层 (3)–(5)](layer.md)，将 $\psi$ 取在一个小片中。远离输入点的部分，三点核绝对值至多 $C l_*^{-D_0}$，只余窗下一次标记总质量，乘全平面二次标记用 Hölder 和 07 [全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。在输入点附近，三点核另付 $1/w_s(y)$，$s$ 为两根距离档。按 03 [真面正则 (5)](../../20261211-ising-c4-03-even-channel/regular.md)对 $q=1$ 的联合积分估计，所得每档 $n$ 次范数至多 $C_n l_*^{-D_0}s g(s)$，对小档可和。得到 (7)。对每枚平移同样成立。

对任意 $L^{-1}\le d,e\le L$，令 $\tau_z$ 表水平支撑平移，$0\le s\le1$。有
$$
   0\le\langle b_d,S_s D u_{\tau_z F_e}\rangle
          \le C L^C(1+|z|)^{-2-2\alpha} .                         \tag{8}
$$
左侧非负由半群保正。对 $|z|\gg L$，按交织及 $D^*D=A$，左侧等于
$$
          -\partial_s\langle u_{F_d},P_s u_{\tau_z F_e}\rangle .
$$
右侧直接对磁二点作一次法向微分，因两个正高度在反射配对中相加，费用为
$C(d+e+s)g(|z|)^2/(|z|^2 g(d)g(e))$。在有界倍 $L$ 内直接用 $\|b_d\|\lesssim d^{-1/2}$ 和另一端同类上盖，增大 $L$ 的固定幂。

将 (7) 的权放回 (8)。对正双线性配对 $(u,v)\mapsto\langle u,S_s v\rangle$ 按三份正权用 Hölder，得
$$
 \begin{aligned}
  |\langle D w_d,S_s D(\tau_z w_e)\rangle|
       &\le C_n L^{C_n}
          \langle b_d,S_s D u_{\tau_z F_e}\rangle^{1-2/n}\\
       &\le C L^C(1+|z|)^{-2-\eta},
 \end{aligned}                                                     \tag{9}
$$
取固定 $n$ 足够大，$\eta>0$。具体权为 $1,|Z_d|^n$ 以及平移后的 $|Z_e|^n$，底测度在两端分别附着 $b_d,D u_{\tau_z F_e}$。后两项各自用 $S_s$ 的二次压缩、(7) 的 $2n$ 版本及另一端的二次范数。Hölder 可先对两侧有限分割用非负矩阵元，再以截断逼近传递，不要求热核有点态密度。$s=0$ 同样成立，此时两侧取同一记录与位置。

## 零动量的极限

由谱演算和交织，
$$
       \langle w_d,B_1\tau_z w_e\rangle
            =\int_0^1 \langle D w_d,S_s D(\tau_z w_e)\rangle\,ds .
$$
因此其 Fourier 变换连续，且 Hölder 模至多 $C L^C |p-p'|^\theta$，其中 $0<\theta<\min(1,\eta)$。在 $|p|\le c/L$ 内，$\widehat\psi(dp),\widehat\psi(ep)$ 的模至少一半。除去二者的乘积（一侧取共轭）即得未磨光两档算子的交叉谱密度。这由平移卷积给出，亦可在这一小带内对任意 Fourier 窗作逆乘子。求和并把档数吸收进幂，得 $m_{X,L}$ 在该圆盘有连续版本，
$$
                    |m_{X,L}(p)-m_{X,L}(0)|\le C L^C |p|^\theta .
$$
按 (6)，相邻二幂版本在公共小带上的差一致至多 $C L^{-\delta}$，包括零点。于是 $m_{X,L}(0)$ 有极限 $m_X(0)\ge0$。取 $L$ 为 $|p|^{-\theta'}$ 附近的二幂，$\theta'$ 充分小，在共同满测集上得到
$$
                |m_X(p)-m_X(0)|\le C |p|^\gamma                    \tag{10}
$$
某个统一 $\gamma>0$。右侧上盖只在零点给一个模，未要求 $m_X$ 在一般点可微。

取 $k_2(X)=m_X(0)/a_X(1)$。长度 $t$ 换单位即使 $B_t^{1/2}V$ 的平方乘子变为 $t^2g_X(t)^2 m_{X_{[t]}}(tp)$，且 $a_X(t)=t^2g_X(t)^2a_{X_{[t]}}(1)$。用 (10) 和固定 Schwartz 窗的快速下降即得 (1) 最后一项。其余项用 05 混合接触及磁两腿，必要时缩小 $\gamma$。混合接触对 Schwartz 窗的推广可直接在其 (2)–(4) 将相关模板换为 Schwartz 相关函数。每个大环的有限阶单位导数仍有统一上盖，扣除仿射项至多再付一倍半径。该稿 (5) 的正高度测试可先取紧支截断，$D P_t\xi(f), B_i f$ 及带单次位置的窗由 05 [二阶差 (1)–(6)](../../20261211-ising-c4-05/regression/taylor.md)和[偏移扣除 (1)–(2)](../../20261211-ising-c4-05/regression/compensate.md)传极限。故所用误差对这些窗也成立。特别取 $f_R(x)=R^{-1} f(x/R)$，在 $X_{[R]}$ 上用 (1) 的 $t=1/R$，对固定 $X$ 得
$$
 \lim_{R\to\infty}\frac{\langle R_i(f_R),B_1 R_j(f_R)\rangle}{a_X(1)}
       =\begin{pmatrix}1&h(X)\\ h(X)&k_2(X)\end{pmatrix}_{ij}
                           \|f\|_2^2 .                            \tag{11}
$$
上述换元可对任意 $R$ 使用。$V$ 的尺度协变见[逐槽稿](velocity.md)，不要求 $R$ 本身是二幂。

## 退化情形

由 (11) 矩阵为正半定。若 $k_2(X)=h(X)^2$，取 $\lambda=h(X)$，则 (11) 中 $V-\lambda\xi$ 的二次型为零。对每个固定 $\tau>0$ 有 $0\le B_\tau\le\max(1,\tau)B_1$。所以同一极限用 $B_\tau$ 仍为零。在 $X_{[\tau]}$ 上用 (11)，得到
$$
      0=k_2(X_{[\tau]})-h(X_{[\tau]})^2+
                            (h(X_{[\tau]})-\lambda)^2 .
$$
两项都非负，于是整条轨道取等且 $h$ 恒定，再用 (1) 即得 (3)。尺度律时 $V=\Delta\xi$，用 (11) 得所述两个值。最后 (4) 在所给频窗上由 (1) 展开三项即可，因 $v_X$ 在各固定避零频环的一切导数有共同上盖。对一般固定 Schwartz 窗，先在面积二次范数下去掉高、低频尾，费用由 (2)、磁两腿和 $v_X$ 有界一致控制，再送截断。这里没有从 $V(f)$ 可由整张磁面预测就推断出短时接触矩阵的秩。
