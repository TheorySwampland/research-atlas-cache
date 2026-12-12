# 外腿若有非真空部分，不能保留有正份额的特征值

ising-max-03，Lacia。题定实际切线列，$z=[z_i]\in\mathcal E$ 单位。用[空环 (1)](annulus.md)、[外腿零动量 (1)](zero.md)、[弯曲远楔](bend.md)、[模比较 (1)](modular.md)、08 [剖面对偶 (1)–(2)][profile]及各自候选前提。只在末段采用 t16w [宏观零旋转 (2)–(3)][tilt]（Git blob `85b202547001`）。在宏观坐标 $(u,v',y')=(u,v/R_i^2,y/R_i)$，$R_i\to_\omega\infty$，取 $b'=R_i^2 b,\ k'=R_i k$，$a,Q$ 不变。沿用外腿密度 $\sigma_i$，将趋一的迹归一化。$p_i$ 为真空投影。

## 两个楔

取任意固定 $\delta,\gamma>0$，各项上记
$$
         X_i=\gamma Q_i-\delta b'_i,\qquad V_i=e^{iX_i}.
$$
在以下两个完整楔代数上，$\sigma_i$ 与真空态的差均按预对偶范数趋零，
$$
       \boxed{\qquad V_i\mathcal M_{i,-}V_i^*,\qquad
                            V_i^*\mathcal M_{i,+}V_i .\qquad}         \tag{1}
$$
此处 $\mathcal M_{i,\pm}$ 是原点的两侧楔。形变参数 $\gamma,\delta$ 不需同阶。尤其负项的 $\delta$ 允许在取原列极限后缩小。

以第一个楔为例，先把它沿 $u$ 方向平移小量 $d>0$。该区域有
$$
                  u>d,\qquad v'<-\delta+
                        \frac{\gamma(y')^2}{1+2\gamma(u-d)} .
$$
它与宏观一枚固定小中心菱形严格类空。确实对菱形内点只须检验变形右楔条件
$$
               v'+\frac{(y'-s)^2}{2(d-u)}>-\delta+\gamma s^2
                       \quad(\forall s).
$$
这里先选 $d>0$ 使 $2\gamma d<1$，再取该中心菱形足够小即可。只需这一枚 $d$。由[偏迹稿 (3)](../shell/reset.md)，在该区域可把 $\sigma_i$ 换成原状态，因固定小中心半径仍夹在 $l_i\ll1\ll L_i$ 间。

原状态在这枚平移后代数上与真空之差趋零。具体取微观剖面 $g_i(y)=\gamma y^2\chi(y/R_i)$，$0\le\chi\le1$，在零点邻域为零，且在 $\gamma(y/R_i)^2\ge\delta/2$ 时为一。则
$$
            -\delta R_i^2+\gamma y^2\le-\delta R_i^2/2+g_i(y).
$$
右边定义的变形左楔更大，真空逼近由[弯曲远楔 (2)](bend.md)的反射式。这里可以直接用二次增长剖面，因为 08 对偶稿允许，$[e^{iH_{n,g_i}}]e^{-ida}z=e^{-ida}z$ 的谱比较不需要逐项剖面有界。最后由 $a$ 在外腿上趋零，$\|e^{ida_i}\sigma_i e^{-ida_i}-\sigma_i\|_1\to_\omega0$，故可撤 $d$。另一侧反射同理。任意固定 $u$ 平移的版本也可用此迹范数界从零平移得到。

## 带秩的必要条件

令 $0\le\rho_i\le\sigma_i$，秩至多 $N_i\ge1$。若 $\lambda_i\to_\omega0$，且
$$
                    \lambda_i\log(1+N_i)\to_\omega0 ,
$$
则对每一固定 $K<\infty$ 有
$$
   \boxed{\quad
       \lim_\omega\operatorname{Tr}\rho_i
          (1-p_i)\mathbf1_{\{a_i\le\lambda_i,\ 2a_i b'_i\le K\}}=0 .
      \quad}                                                       \tag{2}
$$
指示中的第二项是宏观横动量平方加宏观质量平方的上盖，不是联合总能量的上盖。

确实用 (1) 和[模比较 (1)](modular.md)，
$$
           \operatorname{Tr}\rho_i\mathbf1_{\{X_i\ge T\}}
                   \le o_\omega(1)+C\sqrt{N_i}e^{-cT} .
$$
取 $T_i\to_\omega\infty$，使 $\lambda_i T_i\to_\omega0$ 且第二项趋零。先去真空。在每份 $b'>0$ 纤维，$X<T_i$ 使 $Q\le(T_i+\delta b')/\gamma$，而 (2) 的动量投影要求 $a\le\min(\lambda_i,K/(2b'))$。用外横轴
$$
              Q\ge b'(Y')^2,\qquad a\ge(k')^2/(2b'),
                    \qquad Y'=i\partial_{k'} .
$$
两个条件投影的乘积范数至多
$C((\lambda_i T_i+\delta K)/\gamma)^{1/4}$，由一维 Fourier 窗估计。这里只用各自的谱包含，未要求 $a,Q$ 对易。对 $\rho_i^{1/2}$ 用 Hilbert–Schmidt 范数，先取列极限再送 $\delta\downarrow0$，得到 (2)。

## 结合宏观纵动量

现采用 t16w 宏观零旋转稿 (3)，外腿 $b'_i/a_i\to0$ 按非真空谱概率，且[零动量 (1)](zero.md)给 $a_i\to0$。于是
$$
    \boxed{\qquad
      \|(1-p_i)\sigma_i(1-p_i)\|\to_\omega0 .
          \qquad}                                                  \tag{3}
$$
确实可取 $\lambda_i\downarrow_\omega0$ 足够慢包住 $a_i$ 的概率。取 $K=1$，(2) 对 $\sigma_i$ 的每份固定有限特征值截断适用。若保留前 $N$ 个特征值，则剩余算子范数至多 $1/(N+1)$，先取列极限再送 $N\to\infty$。对任意 $N_i$，只要 $\log(1+N_i)$ 乘 $a_i$ 仍在 $\sigma_i$ 上按谱概率趋零，同理有前 $N_i$ 份的非真空总质量趋零。

宏观能量趋零还允许在 (1) 中撤掉 $\delta$。先用任意固定 $\delta>0$，再把两楔分别作反向的 $v'$ 平移，因 $b'$ 在 $\sigma_i$ 上趋零，两次平移在迹范数中都只有 $o(1)$ 代价。故有增强
$$
    \boxed{\qquad
        \operatorname{Tr}\rho_i\mathbf1_{Q_i\ge T}
                  \le o_\omega(1)+C\sqrt{N_i}\exp(-c\gamma T)
                     \qquad(\gamma T\ge1)
    \qquad}                                                        \tag{4}
$$
对任意大而固定的 $\gamma>0$ 分别成立，$o_\omega(1)$ 可依赖 $\gamma$，不依赖 $T,N_i$。因而只要 $\log(1+N_i) a_i$ 在 $\sigma_i$ 上谱紧而未必趋零，仍可先用 $\lambda_i=C_0/\log(1+N_i)$，按 (4) 取 $T=C_1\log(1+N_i)/\gamma$。先放大 $C_0,C_1$ 控制尾，后放大固定 $\gamma$ 使 $\lambda_i T$ 任意小，再用外横轴估计即得相同的非真空消失。

这排除外腿具有有界有效秩且留下非真空质量。它仍允许迹一密度的全部特征值趋零。结论对任意空环选择成立，未从 (3) 推出外腿迹范数趋真空。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[tilt]: ../../20261211-conformal-locality/marginal/tilt.md
