# 任一指定角频带上的一次逆尺度下盖

采用[离窗推进 (1)–(5)](packet.md)、[角带 (2)、(5)](band.md)、[联合谱](mellin.md#联合谱)、[回归平均中存在内段](aperture.md#回归平均中确有内段缺陷)、02 [端点相位 (5)](../../../20261211-ising-c4-02-entropy/front/mode.md#把相位消在一端)及所列候选输入。这里 $\mu$ 是旋转与伸缩在单点能量空间的联合谱测度。提到光向位置概率时另记为 $\mu_{\rm int}$。

## 结论

若 Comparator C 失败，每个非空有界开区间 $S\Subset(0,\infty)$ 都存在有限 $C_S$，使
$$
 \boxed{\qquad
     \liminf_{R\to\infty} R\,
       \mu\{\,j/R\in S,\ |\lambda|\le C_S R^{3/4}\,\}>0 .
 \qquad}                                                           \tag{1}
$$
$j$ 是整数角频率，$\lambda$ 是伸缩频率。相同结论适用于负轴。特别 $\sum_j |j| b_j=\infty$，且任一这样的区间若有一列
$\sum_{j/R\in S}b_j=o(R^{-1})$ 即得 C。这里没有证明反向的不等式。[正质量自由反测 (1)](gaussian.md)达到这一量级，甚至在有界伸缩频率内。

不取 $\lambda$ 截断的版本只用[离窗推进 (1)](packet.md)的固定窗结论。下面先给出非零测试，再处理共同的纵窗宽度。

## 从线段取非零极限

由回归平均中存在内段及 t16w [内段解析性 (1)](../../../20261211-conformal-locality/light/single.md)，可将内段位置 $\ell$ 限在 $S$ 内仍有非零检验。按 02 端点相位 (5) 取 $v=0$，或按该式的证明直接作零相位测试。这说明在一份正测度切线上，存在实光滑紧支 $d$ 于 $-S$，使内部向量
$$
                    \left(\int d(z)\mu_{\rm int}(dz)\right) Z
                                   \ne 0 .
$$
确实其中的系数 $1-\ell/r$ 在内段严格正，选两端小窗和一个负轴小窗即可保持号。$Z$ 是正长度接触波。横反射给 $S$ 上同样的非零检验。取横窗 $c=d$ 或其反射，并在 $Y=0$ 取一非零横窗 $g$，支撑充分小，仍有
$$
   g(Y)G_c Z\ne0,\qquad
     \{|y-z|:y\in\operatorname{supp}c,\ z\in\operatorname{supp}g\}
                                                              \Subset S .
$$
这里随 $Y$ 的连续性直接由 t16w [线段配对 (3)–(4)](../../../20261211-conformal-locality/shellflux/bridge.md)及导数版得到。可在一份正测度集固定这两窗，用可数光滑窗和 (5) 的内段检验即可。再固定非零 $h_+$，光滑紧支在充分小的 $1$ 邻域，使
$$
      \mathcal I=\{\,b|y-z|: b\in\operatorname{supp}h_+,\,
                      y\in\operatorname{supp}c,\ z\in\operatorname{supp}g\,\}
                                                    \Subset S.       \tag{2}
$$
由双代表稠密性，对这些切线分别选一份固定双代表 $\psi$，使[离窗推进 (1)](packet.md)的极限非零。不要求此选择随切线可测。

## 同时收窄纵窗

将[离窗推进稿](packet.md)的 $\chi(x)$ 改为 $\chi(x/d)$，$0<d\le1$，记整窗为 $f_d$。取
$$
                     d=D R^{-1/4},\qquad D\ge1\text{ 固定}.
$$
则与 (1) 右边的配对误差，取上极限后至多 $C_{\psi,c,g,h,\chi}D^{-2}$。为核对此常数，在[双楔误差稿 (1)](boost.md)保留下列尺度依赖，
$$
  \|N_\epsilon^{-1/2}(R^{-1} B_\epsilon L_{f_d}B_\epsilon^*-H_c)\psi\|
      \le C_\psi R^{-1}\big(d^{-2}+d^{-3/2}\log(2R)\big)
                        \qquad(R^{-1}\le d\le1).
                                                                    \tag{3}
$$
常数还依赖固定光滑窗。具体地，$\|\partial^2 f_d\|_2\le C d^{-3/2}$，故该稿低段势及中段半面投影各付 $C d^{-3/2}$ 及 $C d^{-3/2}\log(2R)$。中段的补外余项中，只含横导数时仍按原证明逐档付常数。凡有纵导数，支在 $|x|\asymp d$，故由 $p>1$，
$$
       C d^{-1}\int_0^1 r^{-2}\min(1,(r/d)^p)\,dr
                                                    \le C d^{-2}.
$$
高段只付 $C d^{-1}$。应力真空余项按该稿 (4) 前的计算，硬切第一原函数中 $wF_\epsilon(w)-i$ 由对 $\chi'$ 分部给 $C_j(1+d|n|)^{-j}$，而 $|F_\epsilon|\le C/(\epsilon+|w|)$ 仍成立。因此系数上盖方括号改成
$$
             (|n|+|k|)(1+d|n|)^{-j}+k^2/(1+|n|).
$$
在 $n,k$ 上积分其平方并保留 $\widehat c(k)$ 和至多对数损失，给 $C d^{-3}\log(2R)$。这就证明 (3)。

离窗稿 (2) 的估计只用 $f$ 的支撑和上确界，不依赖 $d$。由 (4) 的 $O(\sqrt R)$ 范数和本页 (3) 得所说误差。特别对上一节各条切线，取充分大的固定整数 $D$ 后，
$$
   \liminf_{R\to\infty}
              R\,\|f_{D R^{-1/4}}\mathcal D_Xg_R\|^2>0 .              \tag{4}
$$
此处只用 $\|\nabla u_R\|\le C_\psi\sqrt R$。固定窗 $d=1$ 时也成立。$D$ 可在一份正测度集固定，因为 (4) 左边可测。确实每一固定 $R$ 的范数由 05 能量余项及标定配对取值，关于 $R$ 连续，故下极限只须取有理参数。

## 角和半径的振荡

令 $\mathcal B_R=\{\,|j|/R\in S,\ |\lambda|\le C_S R^{3/4}\,\}$，取 $C_S$ 充分大，依赖固定 $D$ 及各窗。将证
$$
      \int\|f_{D R^{-1/4}}\mathcal D_Xg_R\|^2d\pi(X)
                         \le C\mu(\mathcal B_R)+O_N(R^{-N}).          \tag{5}
$$
在[联合谱表示](mellin.md#联合谱)中直接作 Fourier 反演。留在 $\mathcal B_R$ 内的部分用全平面 Plancherel，按
$$
   \int R^{-2}|h_+(n/R)\widehat g(k)|^2\sqrt{n^2+k^2}\,dn\,dk\le C
$$
即得。丢掉 $|k|>\sqrt R$ 用同一估计和光滑截断，误差对平均平方任意逆幂小。余下在 $|x|\le C D R^{-1/4}$、$y$ 在 $c$ 支撑内取点值上盖。

先对 $|j|/R\notin S$ 固定 $\rho=\sqrt{n^2+k^2}$，$n>0$。拆开 $\widehat g(k)=\int e^{-ikz}g(z)dz$，对 $k$ 的相位可按方向约定写成
$$
                 -nx+k(y-z)\ \pm j\arcsin(k/\rho)+\lambda\log\rho .
$$
常相位无关。其一次导为 $kx/n+y-z\pm j/n$。由 (2) 和 $|k|\le2\sqrt R$，模至少 $c(1+|j|/R)$。后续任意 $l$ 阶导至多 $C_l R^{-l}(1+|j|/R)$。振幅含 $h_+(n/R)$、截断及 $\rho/n$，每阶导至多付 $C_l R^{-l/2}$。按 [角带稿 (5)](band.md)分部足够多次，给任意逆幂。无需对 $\lambda$ 作限制。

最后对 $|j|/R\in S$ 且 $|\lambda|>C_S R^{3/4}$，固定 $k$ 对 $n$ 分部。相位的一阶导为
$$
                    -x\ \mp jk/\rho^2+\lambda n/\rho^2 .
$$
三项中前两项至多 $C D R^{-1/4}$ 和 $C R^{-1/2}$，末项模至少 $c|\lambda|/R$。取 $C_S$ 大，整个导数模至少 $c'|\lambda|/R$，后续第 $l$ 阶至多 $C_l|\lambda| R^{-1-l}$。振幅在 $n/R$ 上有一致的各阶上盖，另计 $R$ 的固定幂，故每次分部付 $C/|\lambda|$。这些点值估计一致，对有限的 $\mu$ 积分即得 (5)。

由 (4) 及 Fatou，(5) 乘 $R$ 后下极限为正。反射交换 $j$ 和 $-j$ 而不改伸缩，给 (1)。在不交二幂子列上相加得半阶角导数平方发散。若只求无伸缩截断的下盖，取 $d=1$，略去 (3) 和最后一次按 $n$ 分部即可。
