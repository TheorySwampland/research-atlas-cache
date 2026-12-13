# 能带平移下的标记梯度传播与两个时刻的共同大格

ising-max-03，Lacia。用[平均方孔 (1)](collar.md)、t16v [传播 (1)、(3)][prop]（Git blob `8eb788c5aff6`）、07 [方片谱隙 (7)][gap]。以下给出 02 `57883de3` [大方格 (1)–(2)][grid] 所需的向量。只用实际磁切线，不要求伸缩律。$H=D^*D$ 为普通物理能量，$K$ 为标记生成元。

## 从热时到实时间

取半开单位方格 $Q_i$，$i\in\mathbb Z^2$，用 $\Pi_i$ 截标记位置。固定光滑紧支实平台 $\psi$，在 $[0,1]$ 为一。取 $q=2p>2$ 为 t16v 传播 (1) 的可用指数。对 $L\ge1$ 和 $|t|\le C_0$，
$$
  \boxed{\quad
    \|\Pi_i e^{itK}\psi(K/L)\Pi_j\|
            \le C(1+L)^m (1+|i-j|)^{-q}
      \quad}                                                       \tag{1}
$$
其中 $m$ 固定，无关乎需要求和的距离。各单位方格的记录纤维可为无限维。

给出谱演算细节。$A=e^{-K/L}$ 是收缩，按热时传播已有同一空间上盖且无 $L$ 费用。对实 $\lambda$，先证
$$
      \|\Pi_i e^{i\lambda A}\Pi_j\|
             \le C (1+|\lambda|)^n(1+|i-j|)^{-q}.                   \tag{2}
$$
取整数 $r\ge1$，将边长 $r$ 的粗格按编号 $I,J\in\mathbb Z^2$ 排列，写算子矩阵范数
$$
             \|T\|_{(r)}=\sup_{I,J}
                    (1+|I-J|)^q\|T_{IJ}\| .
$$
两项乘积至多付固定倍的两个范数之积，因 $q>2$，按中间格离哪一端较远分两组即可。将 $A=A_0+A_1$ 分为只留 $|I-J|_\infty\le1$ 的部分和其余部分。远块中每个细块距离至少 $c r |I-J|$。两侧各有 $r^2$ 个细块，由矩阵范数上盖
$$
                  \|A_1\|_{(r)}\le C r^{2-q}.
$$
故 $A_0$ 自伴且普通范数一致有界。对 $|v|\le|\lambda|$，近邻矩阵的幂在次数小于 $|I-J|_\infty$ 时该块为零。距离超过 $C(1+|\lambda|)$ 时 Taylor 尾按距离指数小，其内直接用酉性。故
$\|e^{ivA_0}\|_{(r)}\le C(1+|\lambda|)^q$。
在 Duhamel 公式上取整个时间段的上确界，用
$$
             C|\lambda|(1+|\lambda|)^q r^{2-q}\le 1/2
$$
吸收扰动。上确界在每固定 $r,\lambda$ 下有限，由同一矩阵范数的指数级数可知。这样 $r$ 只需取 $1+|\lambda|$ 的固定幂乘大常数并取整。改回单位格付 $C r^q$，得 (2)。

取 $x\in(0,1]$ 上的 $\varphi(x)=x^{-itL}\psi(-\log x)$，在 $x>1$ 用同一公式及固定紧支截断延拓。它在零的固定邻域恒零，每阶导数由 $1+L$ 的固定幂控制。对 $\varphi(A)$ 用 Fourier 反演和 (2) 即证 (1)。$D e^{itH}\psi(H/L)=e^{itK}\psi(K/L)D$ 用标记半群交织和闭梯度的极分解，见 t16v [分解 (1) 后][polar]。

## 共同向量

令 $x_i$ 在每个单位方片内计数有共同上盖，$|x'_i-x_i|\le C_0$，$1\le s\asymp s'$，$|t|,|t'|\le C_0$。以边长 $R\ge C_1(1+s+s')$ 的方格 $G$ 收入 $x_i$。取
$$
  D_i^\circ=e^{itH}(1-P_{s,x_i})e^{-itH},\qquad
  D_i^{\circ\prime}=e^{it'H}(1-P_{s',x'_i})e^{-it'H},
$$
其中 $P_{s,x}$ 表零时半宽 $s$ 的方片外真面条件期望。给定 $H\le L$ 的 $z$，对整个 $G$ 用一份向量
$$
                       z_G=\psi(H/L)F_G z .
$$
这里 $F_G$ 用平均方孔稿的半宽 $3R$ 至 $4R$。有
$$
 \boxed{\begin{split}
    \sum_G\|z-z_G\|^2&\le C R\mathcal E(z),\\
    \sum_G\sum_{x_i\in G}
       \left(\|D_i^\circ z_G\|^2+\|D_i^{\circ\prime}z_G\|^2\right)
       &\le C s^3(1+L)^{2m}R^{-2(q-2)}\mathcal E(z).
 \end{split}}                                                       \tag{3}
$$
第一式因 $\psi(H/L)z=z$。第二式先对第一时刻，07 方片谱隙与重叠度给每个 $G$ 的左侧至多
$$
      C s^3\|\mathbf1_{Q_R(c_G)}
                   e^{-itK}\psi(K/L)D F_G z\|^2 .                   \tag{4}
$$
输入标记在半宽 $3R$ 内为零，在 $M\le|x-c_G|_\infty<2M$、$M=3R\cdot 2^j$ 的一档，(1) 给从此档到目标片的算子范数至多
$$
                  C(1+L)^m R M^{1-q}.
$$
此处将两侧单位格数开根相乘，使用的是空间维数二。按平均方孔 (1)，此档的输入在所有 $G$ 的直和范数至多 $C(M/R)\mathcal E(z)^{1/2}$。相乘得 $C(1+L)^m M^{2-q}\mathcal E(z)^{1/2}$，按二幂可和。另一时刻和偏移中心同理。由此得 (3)。允许任意有限中心子集，常数不变。

这就给 [02 大方格 (1)–(2)][grid]，其中 $s=C_2 L^\delta$，$R$ 可取任意充分大的多项式尺度。因 $q-2>0$，平台和大格尺度先后可选。按该稿 (3) 接 [02 临界能带 (2)][limit] 的 $d>3$ 无损上盖。整面小片的删片范数平方和在原波上没有趋零要求；小量只用于各自的 $z_G$，保留 $z-z_G$ 的总费用以便高次矩插值。

[prop]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
[polar]: ../../20261211-tangent-uniqueness/harnack/rotation/projection.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[grid]: ../../20261211-ising-c4-02-entropy/tile/grid.md
[limit]: ../../20261211-ising-c4-02-entropy/tile/limit.md
