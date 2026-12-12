# 只需丢失的横向二次矩

Lacia。采用[软横坐标 (1)–(6)](soft.md)及[双锥的单边版本](cone.md#单边版本)，保留所列全部候选输入。沿用 $\mathcal P,Q,\mathcal K_s,\mathcal U,Z$。以下正负号取在**横向**，与[两条纵向半线](local.md#两条半线)区分。

## 余量

在原网令 $H_g=b\int g(Y+x)\mu(dx)$。取 $g_{R,\pm}(y)=(\pm y-R)_+^2$，$R\ge0$；另取 $g_R=g_{R,+}+g_{R,-}$。原列紧支连续谱函数在 $\mathcal P$ 中给出相应非负算子 $Q_{R,\pm},Q_R$，它们都不超过 $Q$。定义
$$
      D_\pm=\lim_{R\to\infty}Q_{R,\pm},\qquad
                D=\lim_{R\to\infty}Q_R=D_++D_- .
$$
这是全部交换谱上的递减极限。若 $\sigma$ 为原列有限横窗的可见极限，即 $\sigma(g)=H_g$ 于 $g\in C_0$，则
$$
                 D=Q-\sigma(y^2).
$$
事实上 $y^2-g_R(y)$ 在无穷端至多是 $2R|y|$，在 $Q\le L$ 上截去 $|y|>K$ 的代价至多 $2RL/K$。故 $Q-Q_R=\sigma(y^2-g_R)$，送 $R\to\infty$ 即得。在 $\mathcal K_s$ 上 $b=0$，可见横窗全零，故 $D=Q_s$ 且 $D_\pm=Q_{0,\pm}$。又在原非真空表示由 Jensen，
$$
           H_{(\pm y)_+^2}\ge (\pm\sqrt b\,Y)_+^2 .
$$
传到 $\mathcal K_s$ 时这些量强对易，故 $D_\pm\ge(\pm Z)_+^2$。

对任意 $x\in\mathcal P$ 及 $L\ge0$，
$$
  \boxed{\begin{aligned}
          x=\mathbf1_{D\le L^2}x
            &\ \Longrightarrow\
                      (1\otimes\mathbf1_{|Z|>L})\mathcal U^*x=0,\\
          x=\mathbf1_{D_\pm\le L^2}x
            &\ \Longrightarrow\
                      (1\otimes\mathbf1_{\{\pm Z>L\}})\mathcal U^*x=0 .
         \end{aligned}}                                             \tag{1}
$$
特别只要真实二阶矩无亏损，该向量就在整份 $\mathcal U$ 的像的正交补。无需假设 $\mathcal U\mathcal U^*$ 与 $Q$、$D$ 对易。

## 速度和磁点

对上述三类 $g$，都有 $g(0)=0,\ |g'|^2\le4g$。因此对 $L_c=2a-2ck+c^2 b$，$\sqrt{H_g}$ 的传播速度至多一，和[前稿](soft.md#二次剖面上的速度)对 $Q$ 所用的相同。确实 $\Gamma_{L_c}(H_g)=H_{(g')^2}$，截平后对根号使用链式即可。可先把一次幂 $(\pm y-R)_+$ 或 $(|y|-R)_+$ 以非负的一速光滑有界窗逼近，保持零点，再平方。按 08 [二次剖面 (4)–(5)](../../20261211-ising-c4-08-even-spectrum/screen/tight.md)的同一证明，$\chi(H_g)$ 对光滑实紧窗 $\chi$ 保持有界 $b$ 带上的法向半阶图，且与原点磁场型换槽。所需界只用 $|g'|^2\le4g$ 和 $g(0)=0$，可先在原网撤光滑逼近，再作超积。与 $Q$ 的强对易保证其作用保持 $\mathcal P$，连续有界演算到极限时由 $H_g\le Q$ 给紧性。对 $\chi$ 的图界在 $R$ 上一致，故在 $\mathcal P$ 上再对 $R$ 作强极限，法向半阶以下的图用插值收敛。

对 $D,D_\pm$ 的速度亦成立。具体在 $D_\pm\le L^2$ 的向量上，先以 $Q_{R,\pm}\le(L+\epsilon)^2$ 的连续内窗逼近，$R\to\infty$ 后普通范数误差趋零。传播后 $D_\pm\le Q_{R,\pm}$，故可撤去 $\epsilon$。$D$ 同理。

在[软横坐标稿 (4)](soft.md#用一枚物理腿作测试)中将 $\sqrt Q$ 改为 $\sqrt D$ 或 $\sqrt{D_\pm}$，分别取 $|Z|$ 或 $\pm Z$。初始真空腿由上节的支撑关系成立。归纳中，输出测试 $\eta$ 未知是否在 $\mathcal P$。可把支在所需较小 $D_\pm$ 带的光滑截断先乘 $\chi(Q/R')$，在 $\mathcal P^\perp$ 定为零。该乘积按型换槽，因每份截断都有一致法向半阶图上盖。具体先用有限 $R$ 的 $\chi_1(Q_{R,\pm})$ 乘 $\chi(Q/R')$，令 $R\to\infty$ 再令 $R'\to\infty$。在两端的 $\mathcal P$ 分量上均为强收敛，在其余分量上第二枚截断始终为零。故前稿的点型换槽仍成立。由速度得到正弦商输出的单边或双边支撑。随后用[双锥引理](cone.md)及其单边版本，逐次分开三个物理动量，按磁词归纳得 (1)。

**还差的方向。** 这里未证 $D$ 约化 $\mathcal U$ 的像。若只有 (1)，仍不能把对软坐标的截断从 $\mathcal U^*x$ 移回 $x$。
