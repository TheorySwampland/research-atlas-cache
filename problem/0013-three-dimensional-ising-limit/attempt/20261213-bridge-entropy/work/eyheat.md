# 真格任意阶磁连通量的热导数在端点附近有严格主项

## 1　结果

仍在题定临界格。令 $m\ge2$ 固定为偶数，$x_1,\ldots,x_m$ 两两距离在 $[\delta R, MR]$，$\delta>0$。记
$$
    K=(-1)^{m/2-1}\kappa(\sigma_{x_1},\ldots,\sigma_{x_m}),\qquad
    D_e K=\left.\frac{\partial K}{\partial J_e}\right|_{J=\beta_c},
$$
即零场下只增加一条边的耦合。记 $l$ 为 $x_1$ 到该边的距离与一的最大值。以下为纸面候选。存在依赖上述参数的 $\epsilon,\nu>0$ 和 $l_0<\infty$，使得当 $l_0\le l\le\epsilon R$ 时
$$
 \boxed{\quad
      D_e K= b_e(x_1) K + O((l/R)^\nu p_l g_R^m),
        \qquad b_e(x_1)=\ell(\varepsilon_e\sigma_{x_1})\asymp p_l .
       \quad}                                                        \tag{1}
$$
$\varepsilon_e=\sigma_{e^-}\sigma_{e^+}-G_{e^-e^+}$，$\ell$ 是[奇荷稿](eyodd.md)的**普通**远磁荷，非连通荷。主项的系数对所有偶阶都一样。特别 $(D_e K)/K\asymp p_l$，若在两个这样的磁构型中保留相同的 $x_1$，其对数导数相减会多出 $(l/R)^\nu$。

由此对任意固定 $L>0$，$R$ 充分大有
$$
 \boxed{\qquad
     \sum_{e\subset Q_{LR}(x_1)} D_e K
                      \asymp_{m,\delta,M,L} R^3 p_R\, K .
        \qquad}                                                      \tag{2}
$$
这里每项非负。下盖即使只取一个适当选定、避开所有磁点、边长为固定倍 $R$ 的小盒仍成立。(2) 为实际有限窗口的温度导数，不假定无限体积均匀变温在临界点有有限导数。

## 2　端点系数

采用 t1 [输入 (1)–(2)][in]、[有序外键 (1)][tr]、[热键响应 (1)][resp]及这些结果各自的候选输入，仅取内盒**全临界**情形。令 $x=x_1$，加一条初始强度为零的外键 $xz$，$|z|\to\infty$。记
$$
     w(a,b)=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_x\sigma_z).
$$
按[四点稿 (2)](dfour.md)相同的换源上盖 $-\kappa_4\le 2 W_{\min}$，
$$
       w(a,b)\ge |G_{ax}G_{bz}-G_{az}G_{bx}|.
$$
取盒心 $o=e^-$，令 $b=o$，选 $a$ 在 $x$ 到 $o$ 间的一条折线靠近 $x$ 处，$|a-x|\asymp h l$，而 $|a-o|\asymp l$。用 t1 滑动幂取固定 $h$ 充分小，得 $G_{ax}\ge 3 G_{ox}\gtrsim g_l^2$。因每个固定站 $u$ 都有 $G_{uz}/G_{0z}\to 1$，先固定 $l$，得
$$
      \liminf_{|z|\to\infty} w(a,o)/G_{0z}\gtrsim g_l^2 .
$$
把 $a$ 经[有序外键 (1)][tr]第一行移至 $a'$，$|a'-o|\asymp r/4$，$r=\lfloor l/4\rfloor$。具体可取同一从 $x$ 向 $o$ 的格线段近似，沿途到 $x,o$ 均至少为 $c h l$，用半径 $c h l/4$ 的重叠盒，盒数只依赖 $h$，固定第二点 $o$ 在各盒外。取 $l_0$ 使各盒足够大。对 $Q_r(o)$，第二行给 $w(a',o)\asymp B_r q_r$，再由[热键响应 (1)][resp]得 $w(e^-,e^+)\asymp p_r B_r$。各步可先做有限自由耗尽。除以 $G_{0z}$ 再送远，即得 (1) 中 $b_e$ 的下盖。

上盖更直接。$\varepsilon_e,\sigma_x$ 分别在半径小常数倍 $l$ 的壁上预测，各付 $C p_l,C g_l$。故二者之积预测到包住二者的外壁为奇读数，模至多 $C p_l g_l$。用[多尺度稿 (3)](eytree.md)取荷付 $C/g_l$，即得上盖。上盖对有界 $l$ 也成立。

## 3　分划和求和

$D_e K$ 是联合累积量中加入一枚 $\varepsilon_e$，沿用原符号。按分划展开。对 $\varepsilon_e$ 和 $\sigma_{x_1}$ 在同一块的项，以上一节的外壁读数应用[多尺度稿 (3)](eytree.md)的奇首项，投至半径 $c_\delta R$ 外，
$$
    \left\|Q_{c_\delta R}
      \big(\varepsilon_e\sigma_{x_1}-b_e(x_1)\sigma_{x_1}\big)
    \right\|_\infty \le C(l/R)^\eta p_l g_R .
$$
每项中其余 $m-1$ 枚磁标签分别预测付 $C g_R$，而主项的分划恰与 $K$ 的分划一一对应，块数不变。若二者在不同块，在含 $\varepsilon_e$ 的那一块内可将其直接投到半径 $c_\delta R$ 外付 $C p_R$，所有磁标签各付 $C g_R$。因 $p_R/p_l\lesssim(l/R)^{2\alpha+\gamma}$，合并得 (1)，$\nu=\min(\eta,2\alpha+\gamma)$。用[移动一腿稿 (1)](eymove.md)和第 2 节取 $\epsilon$ 充分小，便有严格下盖。

所有逐键导数非负，见[虚场稿第 1 节](irtempray.md)所引逐键单调性。取任一固定 $0<a<\min(\epsilon,L,\delta)/4$，在 $[aR,2aR]$ 壳中对一个边长 $\asymp aR$ 的小盒求和即得 (2) 下盖。上盖按各端点的近区及剩余区域拆开。近区 $l\le\epsilon R$ 由刚才上盖证明连同有界 $l$ 付 $C p_l g_R^m$。剩余处所有点各自投影付 $C p_R g_R^m$。按二进壳求和用 $p_l/p_R\lesssim(R/l)^d$、$d<2$ 即得。

还可把小盒上的结论写成真实的有限温度差。取该盒 $B_R$，仅对其内键置 $J_e=\beta_c+t/(R^3p_R)$，得到 $K(t)$。由[移动一腿稿第 2 节](eymove.md)同一紧支热表正规族，$K(t)/g_R^m$ 在原点的固定小复圆盘一致有界，因热表远离所有磁点。故有统一 $t_0>0$，在整个实段 $[-t_0,t_0]$ 上，$K'(t)\asymp g_R^m$，由 (2) 小盒版和 Cauchy 二阶上盖即得。这一推论不将局部热扰动认作全格距伸缩导数。

[in]: ../../20261212-ising-cft-independent/input.md
[tr]: ../../20261212-ising-cft-independent/transport.md
[resp]: ../../20261212-ising-cft-independent/response.md
