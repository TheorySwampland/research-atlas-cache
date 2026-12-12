# 单纤维远位置尾的定量误差

Lacia，ising-c4-06。沿用[单切线等距稿](fiber.md)及[反演稿](kernel.md)的候选输入。也可取 [02 单切线二重对易子](../../20261211-ising-c4-02-entropy/review/local.md)作二阶取等的输入。常数对实际切线 $X$ 一致。

## 结论

记 $\tau_X(x)=\frac18\int M^3 e^{-M|x|}dD_X(M)$。对 $f\in C_c^\infty(\mathbb R^\times)$，$v\ge2$，
$$
 \boxed{\quad
       v^2\langle Z_v,G_X(f)Z_v\rangle
                   =\int f(x)\tau_X(x)\,dx+O_f(v^{-1/2}) .
 \quad}                                                            \tag{1}
$$
对 $r>0,\ Rr\ge2$，同一估计也给
$$
   R^3r^2\langle Z_r,G_X(f(\cdot/R))Z_r\rangle
              =R^4\int f(x)\tau_X(Rx)\,dx+O_f((Rr)^{-1/2}).         \tag{2}
$$
这里右侧保留了 $X$ 的剪切谱在相应尺度上的值。实 $f$ 可同时用于 $r<0$，只需在误差与范围中换成 $|r|$。

## 频率窗中的定量核算

令 $L\ge 4$，$H=\sqrt L/2$。采用[单切线等距稿的小窗](fiber.md#消去动量平均)，中心 $\pm L$，宽度 $H$。将 $w$ 换为实偶的光滑有号窗，支在 $[-1,1]$，满足
$$
             \int w=1,\quad \int u^2w(u)\,du=0 .
$$
可由非负偶窗与其半宽版本作线性组合。下文 $\operatorname{av}$ 是这两个窗的半和，绝对权的总质量一致有界。要证实 $g$ 时
$$
   \operatorname{av}\|D_{|v|}K_v(g)\|^2
     =\int\langle B_g(x),\mu_X(dx) B_g(x)\rangle+O_g(L^{-1/2}).      \tag{3}
$$
难点是直接取[等距稿 (2)](../light/isometry.md)的误差会用到发散的 $Z$ 图范数。先将 $B_g$ 分成两类有限和或连续积分。以下允许一个常复系数。

* 普通项为 $e^{-iqx}u$，$u\in\operatorname{Dom}M$，图范数乘至多多项式的动量权后仍对 Fourier 系数绝对可积。
* 特殊项为 $l(x)Z_r$，$r=0,\pm1$，$l$ 光滑紧支且离零。

这正是[奇异输入分解](../light/isometry.md)分出 $-qJ_w[M/(1+M^2)]$ 后的情形。两普通项按[核验稿的极化](audit.md#极化与平均)，平移权积分的误差为 $O_{p,q}(H^{-1}+L^{-1})$，其余项为 $O_{p,q}(L^{-1})$。在 $|p|+|q|\le L/4$ 上常数至多是两动量的固定多项式乘两图范数。外侧可直接用乘子图范数上盖和迅降。特殊项的配对如下处理。

## 共用一枚离零截断

令 $\chi$ 为实的光滑离零紧支窗，在所有特殊项的系数支撑的一个开邻域内为一。在特殊与普通项的混合配对中，将普通项拆成乘 $\chi$ 及乘 $1-\chi$ 的两份。先处理两槽都能共用 $\chi$ 的情形。对特殊项系数写 $l=\chi l$，并将后一因子作 Fourier 展开。故两槽的振荡算子均是
$$
              C_a=G_X(\chi e^{iax}),\qquad a=v-p .
$$
另一槽的动量为 $b=v-q$。对 $u=Z_r$ 用 [02 调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)，有
$$
 \|C_a u\|+(1+|a|)^{-1}\|M C_a u\|\le C_\chi .
$$
这也对所有小截断 $u_\epsilon$ 一致成立，因为 $G_X(\chi e^{iax})$ 的模至多 $C_\chi\min(1,\Lambda^2)$，方差上盖至多 $C_\chi(1+a^2)\min(1,\Lambda^2)$，短长度源与平方乘子配对的误差一致有界。普通输入则在右边乘其质量图范数。

在[极化式](audit.md#极化与平均)中把 $A_a$ 换成 $C_a$。主项除以二为
$$
         ab\langle u,(G_X(\chi^2e^{i(b-a)x})-C_{-a}C_b)z\rangle ,
$$
其中 $u,z$ 为两槽输入。导数落到 $\chi$ 上的其余项是 $O(1+|a|+|b|)$，因为每个配对都含离零窗，算子模由 $C\min(1,\Lambda^2)$ 上盖。需单独核算末端的 $m(u,C_{-a}C_b z)$，$m(y,w)=\langle My,Mw\rangle$。

* 若 $u$ 普通，先用 $C_b z$ 的图上盖，再使用 $C_{-a}$ 的乘子图估计，费用为 $O(1+|a|+|b|)$。
* 若 $u=Z_r$，使用同一尺度的调和近似，移回 $M^2u_\epsilon$。普通部分 $-r^2u_\epsilon$ 与两窗的配对一致有界。短源部分支在 $\Lambda\le C\epsilon$，范数至多 $C\epsilon^{-5/2}$，且该处 $\|C_{-a}C_b\|\le C_\chi\epsilon^4$。另一槽近似的普通范数至多 $C\epsilon^{-1/2}$，故误差 $O_\chi(\epsilon)$。另一项 $m(C_a C_{-b}u,z)$ 对称处理。

这样可先在每个 $a,b$ 上解除近似，再按 $v\mapsto p+q-v$ 交换能量两项。两项都由 $C(1+|a|)(1+|b|)$ 上盖。普通与特殊项共用截断时，所得平均误差和两普通项一样为 $O(H^{-1}+L^{-1})$，乘以可积分的动量多项式权。主项的 $-C_{-a}C_b$ 与普通配对相消，剩下两槽中 $\chi^2$ 的膨胀配对，正是所需。

## 分离的两槽

仅余 $l(x) Z_r$ 与 $(1-\chi(x))e^{-iqx}u$ 的配对，支撑间隔 $\delta>0$。对 $G_X(e^{ivx}l)Z_r$ 及 $MG_X(e^{ivx}l)Z_r$，作为 $v$ 的 Hilbert 空间值温和分布，Fourier 支撑都在 $\operatorname{supp}l$。前者按定义，后者在 $\operatorname{Dom}M$ 的测试上把 $M$ 移过去即可，因范数至多线性增长。另一槽相同。故两槽的普通及质量内积 $\mathcal P(v)$ 的 Fourier 支撑都在 $|\xi|\ge\delta$，且
$$
        |\mathcal P(v)|\le C (1+|q|)^2
                   (1+|v|)^j(\|u\|+\|Mu\|),\qquad j=0,2
$$
分别对应普通及质量内积。支撑论证可先投影至有限维，对每对标量分布使用一端 Fourier 紧支下的卷积，再按上述上盖取极限。

将配对权 $\omega(v)v^{-j}$ 替换为其高通部分，扣去一枚 Fourier 支在 $|\xi|<\delta$ 且在零附近为一的 Schwartz 卷积。按 $v=\pm L+Hs$，每一侧的权为 $H^{-1}L^{-j}$ 乘一枚支在固定紧集、各阶导数一致有界的 $s$ 窗。其高通部分在 $s$ 频率 $|t|<c H$ 为零，故任意固定 Schwartz 半范数为 $O_N(H^{-N})$，可直接对 Fourier 乘积及其导数估计。这使与 $\mathcal P$ 的配对为 $O_N(H^{-N})$ 乘相同的普通输入权。膨胀配对本来为零。积分普通项即证 (3)。这里的分离支撑方法也见 [02 高频稿 (4)](../../20261211-ising-c4-02-entropy/high.md#一份高频读数)。

## 三阶差商

在 [02 长度尾 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)上再对参数微分，与[单切线稿](fiber.md#单纤维能量)一样，对 $0\le j\le3$ 得
$$
     \|\Lambda\partial_v^j Z_v\|\le C_j v^{-1/2-j}.
$$
确实每次求导至多多付 $C v^{-1}(1+vR)$，长度门槛为 $R$，指数尾仍可积。对固定离零支撑的 $g$，在 $|v-L|\le H$ 有
$$
 \left|\partial_v^3\big(v^2\langle Z_v,G_X(g'^2)Z_v\rangle\big)\right|
                        \le C_g L^{-2}
$$
因为普通乘子由 $C_g\Lambda^2$ 上盖。正侧小窗的前两阶矩为零，故其平均与 $v=L$ 处的值相差 $O_g(H^3 L^{-2})=O_g(L^{-1/2})$。实结构使 $K_v$ 的能量偶。代入 (3)、[单切线稿 (3)](fiber.md)和[核公式 (1)](kernel.md)，得到 (1) 对 $g'^2$ 成立。用 $g'k'$ 的实极化与张成延伸至一切 $f$。最后把 (1) 用于 $\sigma_{\log R} X$ 和 $v=Rr$ 即得 (2)。
