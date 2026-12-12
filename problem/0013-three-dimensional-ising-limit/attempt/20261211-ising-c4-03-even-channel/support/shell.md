# 只用一条磁点列与一圈原格自旋的有限矩阵

ising-03，Lacia。版本 2，2026-12-12 UTC。使用[单面矩阵 (1)–(4)](disk.md)、[一枚格点 (1)](site.md)、t13s [局部投影 (1)–(6)](../../20261211-tangent-uniqueness/fk/projection.md)、[格片传递 (1)–(3)](../../20261211-tangent-uniqueness/fk/subplane.md)及其候选前提。后两稿的 Git blob 为 3816f5cac、01a57bbb6。下述检验直接在题定三维最近邻临界自由态上使用。没有无穷维矩阵拟逆的收敛假设，也没有真空酉词的上确界。

**版本修订。** 同[单面稿第 2 版](disk.md)区分增广菱形网与磁网。(2) 的等号对应增广网，对原磁网保留所需的上界方向。另见 02 [正权与中心盘一枚自旋](../../20261211-ising-c4-02-entropy/glide/site.md)，采用同一类正的换片权，那里只需真实时间零的中心盘与一枚格点，读数更精简。

## 有限原格数据

取整数 $n\ge1$，固定 $T=2^n$、$r=T-1/T$、$s=T-3/(4T)$。选两个有界开片 $U,V$，边界由有限条坐标线段组成，满足

$$
             D_r\Subset U\Subset V\Subset D_s .
$$

$D$ 为零面圆盘。可取足够细的方格作内外两次阶梯逼近。对每个 $n$ 固定一组即可。取整数格距尺度 $R\to\infty$。零面上按 $RU,R(V\setminus U)$ 及其余部分分为 $a,e,c$ 三组记录，取整固定，边界站可一致归属任一侧。$a$ 与 $e$ 都是有限自旋表。以下的 $a,b$ 作为矩阵标签时表示内片的两种可能图样，$1_a$ 表实际内片图样恰为 $a$。

给定环带 $e$，令 $J_0(a)$ 为原格 Boltzmann 指数中零面内至少一端落在内片的键和，$B_-(a)$ 为这些内片站通向负侧第一层的跨层键和。每条键只计一次，系数是题定临界值。定义正权与实矩阵

$$
 \begin{aligned}
    W_{ab}&=\exp\big((J_0(b)-J_0(a))/2+B_-(b)-B_-(a)\big),\\
    S_{ab}&=E[1_a W_{ab}\mid e],\\
    (H_j)_{ab}&= g_R^{-1}E[1_a W_{ab}\,\sigma_{jR e_0}\mid e],
        \qquad j=1,\ldots,R+1,\qquad
        g_R^2=G(Re_0).
 \end{aligned}                                                       \tag{1}
$$

$W_{ab}$ 作用于负侧，正侧插入自旋。$S$ 为实对称半正定矩阵，$\operatorname{Tr} S=1$，每个元素严格正。$H_j$ 一般不对称。令

$$
 \begin{gathered}
   B=\sum_{l=0}^R (-1)^l{iT\choose l}
               \sum_{j=0}^l(-1)^j{l\choose j}H_{1+j},\qquad
   \mathcal L_S A=SA+AS ,\\
   \mathfrak d_{n,R}=2E_e\langle B,\mathcal L_S^\dagger B\rangle_{\rm HS}
                              -\frac{G(2Re_0)}{G(Re_0)} .
 \end{gathered}
$$

$\mathcal L_S^\dagger$ 在正谱取倒数，在核上取零。$\langle B,A\rangle_{\rm HS}=\operatorname{Tr}(B^*A)$。等价地可把 $B$ 的实部与虚部分开读两份实二次型。**全部随机输入只用实的原格 Gibbs 期望，系数叠加仍有正负。**

## 一个标量的判据

有

$$
 \boxed{\qquad
           \sup_{n\ge1}\limsup_{R\to\infty}\mathfrak d_{n,R}
               =\mathcal C_1^{\rm aug}\ \ge\ \mathcal C_1 ,
       \qquad}                                                       \tag{2}
$$

其中 $\mathcal C_1^{\rm aug}=\sup_X\langle\psi_1^X,(2R_X^{\rm aug}-1)\psi_1^X\rangle$，$\mathcal C_1$ 是一枚格点稿 (1) 的磁网读数。上确界也等于 $n\to\infty$ 的极限。因此只须对每个固定 $n$ 有 $\limsup_R\mathfrak d_{n,R}\le0$ 即得完整 C。下文证明等式，没有得到所需符号。

## 原格正权与投影

对每个 $e$ 令 $\nu_e,\rho_e$ 分别为内、外记录给定 $e$ 后的条件边际。记

$$
      d\pi(da,dc\mid e)=\theta_e(a,c)^2\,\nu_e(da)\rho_e(dc),\qquad
           C_e(a,c)=\sqrt{\nu_e(a)}\,\theta_e(a,c).
$$

按[整面条件独立](line.md#两次极限与面条件均值)及 t13s 投影稿 (5)–(6) 的换片公式，

$$
 \begin{aligned}
 S_{ab}&=\int C_e(a,c)C_e(b,c)\,d\rho_e(c),\\
 (H_j)_{ab}&=\int C_e(a,c)C_e(b,c)\,u_{j,R}(a,e,c)d\rho_e(c),\\
  u_{j,R}&=g_R^{-1}E[\sigma_{jRe_0}\mid a,e,c].
 \end{aligned}                                                       \tag{3}
$$

具体地，在 $a,e,c$ 已给定时，负侧权的条件均值是 $p(b\mid e,c)/p(a\mid e,c)$ 的正平方根。将 $a$ 翻到 $b$ 涉及面内键和、上下两份跨层键和，后两份的条件指数平均相同且独立，所以平方根只需 $W_{ab}$ 的单侧权。正侧单点保留原条件均值。由此 (3) 成立，$S$ 的性质随即得到。无限外记录已在 (1) 中积掉。

在原格零面空间乘 $C_e$ 后，纤维变成内片计数空间与外记录 $L^2(\rho_e)$ 的张量积，真空矩阵为 $C_e$。令 $w_{T,R}$ 为 $B$ 定义中将各 $H_j$ 换成 $u_{j,R}$ 的线性组合。设 $\mathcal A_{n,R}$ 在每个 $e$ 上是内片的全矩阵代数。对任意矩阵 $A$，

$$
 \begin{aligned}
      \langle w_{T,R},A\Omega\rangle_e &=\langle B,A\rangle_{\rm HS},\\
      \|A\Omega\|_e^2+\|A^*\Omega\|_e^2
                            &=\langle A,\mathcal L_S A\rangle_{\rm HS}.
 \end{aligned}
$$

所以 $B$ 自动垂直于 $\ker\mathcal L_S$。按真空图投影的变分式，

$$
     E_e\langle B,\mathcal L_S^\dagger B\rangle_{\rm HS}
           =\|\operatorname{proj}_{\mathcal G_{n,R}}(w_{T,R},0)\|^2,
                                                                    \tag{4}
$$

$\mathcal G_{n,R}$ 为该代数的真空双槽图。这里不要求原格有限矩阵的真空为循环或分离。

## 点预测的强收敛

固定 $n$，沿给出实际切线 $X$ 的原格列。对固定 $j$，$u_{j,R}$ 与面迹的有界连续柱函数配对收敛到 $u_j$ 的配对，由射线稿的[单点近似](line.md#共同尾与点波)。又 $\|u_{j,R}\|_2^2=G(2jRe_0)/g_R^2\to G_X(2j)$，恰等于 $\|u_j\|_2^2$。先将极限 $u_j$ 以零面有界连续柱函数逼近，以上两式即给在面迹共同收敛耦合下的二次强收敛。

格面间一步算子为相隔 $R$ 格的条件转移 $P_R$。在格面 $L^2$ 中它是自伴正压缩，由反射正性及 Markov 性。$u_{j,R}=P_R^j\Sigma/g_R$，其中 $\Sigma$ 是零层原点自旋，且 $\|P_R^{1/2}\Sigma/g_R\|^2=1$。所以单面稿 (1) 对格面上任意有限两截断的差有相同的 $C_T(1+L)^{-1/2}$ 上盖，与 $R$ 无关。先固定 $L$ 再送 $R$，最后送 $L$，得到用 $L=R$ 的 $w_{T,R}\to w_T$ 于同一耦合的二次空间。这里不对 $n$ 统一。

## 由两侧投影夹住极限

令 $r_0=\theta_e^2$。t13s 局部投影稿 (2) 给 $r_{0,R}$ 在共同耦合下于每个有限次空间强收敛，且有统一双向界，常数可随 $n$ 变。该稿写矩形时的末步也覆盖这里的有限直角折线。具体将 $U$ 切成有限个直径小于内外间距十分之一的矩形，条件密度按给定 $e$ 与此前内片的顺序分解。每一份目标矩形可用立方截面和 $c$ 隔开，给定资料均为有限直角折线区域。按该稿 (3)–(4) 沿截面去掉薄带后取四核比，再用薄带信息统一去限即可。有限个因子相乘保留同一收敛。

因此下面两个投影及它们与有界片迹乘法的任何固定有限乘积都有二次强收敛，

$$
 \begin{aligned}
    Q_a f &=r_0^{-1/2}E[r_0^{-1/2}f\mid e,c],\\
    Q_c f &=r_0^{-1/2}E[r_0^{-1/2}f\mid a,e].
 \end{aligned}
$$

第二个用 t13s 格片传递 (2) 给定 $a,e$ 的有限区域即可，外记录本身可以无界。两个在乘 $\theta_e$ 后分别为内、外条件边际的常数投影。$Q_a$ 与 $(a,e)$ 所有有界乘法生成 $\mathcal A_n$，$Q_c$ 与 $(c,e)$ 的全部有界乘法生成 $\mathcal A_n'$。此处用 $U,V$ 取代单面稿的两个内圆盘，仍有 (2) 的代数夹逼，因为 $D_r\Subset U\Subset V\Subset D_s$。用有界连续柱乘法已经够生成，按可测秩一核或双交换子即可验证。格上对应的第二代数也与第一代数对易。

取连续 $\mathcal A_n$ 的真空图 $\mathcal G_n$。每枚有界生成词及伴随的真空向量可由上述格面词同时强逼近。故由投影变分式，

$$
       \liminf_R\|\operatorname{proj}_{\mathcal G_{n,R}}
                              (w_{T,R},0)\|^2
              \ge\|\operatorname{proj}_{\mathcal G_n}(w_T,0)\|^2 .
$$

另一方面，连续 $\mathcal G_n^\perp$ 是交换子代数的双槽图在第二槽变号所得，因为连续真空对该中间代数循环且分离。也可直接在单面稿的 Schmidt 基上看，每对系数 $(s_j,s_i)$ 的正交补由 $(s_i,-s_j)$ 张成。格上对易已足够保证第二代数的变号图包含于 $\mathcal G_{n,R}^\perp$。故对正交补投影有同一方向的下极限界。两边相加的全范数平方收敛，两个下极限界必均取等。这一步没有对变动小本征值取统一拟逆。

综上，(4) 代入 $\mathfrak d_{n,R}$ 后沿所选切线列收敛到单面稿 (3) 的 $D_n(X)$，其中内外分区改用上述 $U,V$。固定 $n$ 取 $\limsup_R$ 等于取全体实际切线的上确界，因整数尺度取遍且归一族紧。最后取 $n$ 的上确界，和切线上确界交换即可。单面稿 (4) 仍成立，给增广网读数。再用其后的真空图包含，证 (2)。
