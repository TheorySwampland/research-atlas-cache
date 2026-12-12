# 真实前沿在每一层有限静止自旋上都已达到

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态 Ising 的任一实际磁切线，增广网，去真空，取翻号奇内部空间。采用本端[真长度普通前沿 (1) 及末节](length.md)（Git blob 48a7f0f638ce）、12 [有限自旋稠密 (1a)][dense]（bb8b5d8b90b8）、[降阶 (3)][lower]（d0bcd27dd0ea）、t16w [层闭包 (1)][match]（1bb2f80d733e）及各稿的候选前提。$M>0$ 是质量，$S$ 是整数静止自旋，$\Lambda$ 是真实长度。这里不要求标准整锥、伸缩不变测度或低质量估计的常数对自旋上限一致。

## 结论

令 $\mathcal K_j=\mathbf1_{|S|\le j}\mathcal K$，在其上记
$$
      \mathbf1_{R_j\le r}\mathcal K_j
           = \mathcal K_j\cap\mathbf1_{\Lambda\le r}\mathcal K
                \qquad(j=0,1,\dots).
$$
交取真正的子空间交。$\Pi_+$ 为整未来锥标准部分的内部投影，$\mathcal R_+$ 用[真长度前沿稿](length.md#结论)的模质量坐标及 Fourier 号。对每个 $v\in\mathcal K_j$ 和每个实 $\ell$，
$$
 \boxed{\begin{aligned}
    \lim_{t\to\infty}\|\mathbf1_{R_j>t+\ell}e^{-itM}v\|^2
        &=\lim_{t\to\infty}\|\mathbf1_{\Lambda>t+\ell}e^{-itM}v\|^2
          =\int_\ell^\infty\|\mathcal R_+v(u)\|^2du,\\
     \lim_{t\to\infty}
     \|(\mathbf1_{\Lambda\le t+\ell}
                     -\mathbf1_{R_j\le t+\ell}) e^{-itM}v\|&=0 .
 \end{aligned}}                                                     \tag{1}
$$
允许 $\ell$ 同时趋于任一实数。反向波用过去整锥。特别 $j=0$ 即覆盖全部单磁列，包括对奇异质量作任意有界可测截断。结论是偏移固定下的普通时间极限，未给偏移为负且随 $t$ 线性变化时的误差。

## 两份空间上的前沿

为方便取 $j=\infty$ 时 $R_\infty=\Lambda$。沿[真长度普通前沿稿的末节](length.md)在每层取
$$
 \begin{gathered}
      \mathcal D=\begin{pmatrix}0&M\\M&0\end{pmatrix},\qquad
         X_j=\operatorname{diag}(R_j,\widetilde R_j),\\
      \mathbf1_{\widetilde R_j\le r}\mathcal K_j=
         \bigcap_{\epsilon>0}\overline{
               M(\mathbf1_{R_j\le r+\epsilon}\mathcal K_j
                                         \cap\operatorname{Dom}M)} .
 \end{gathered}
$$
每个 $R_j$ 的余弦传播速度至多一，因为 $M$ 约化自旋，且在 $\Lambda$ 上传递至多 $|t|$。前稿的正弦与余弦证明适用，$e^{-it\mathcal D}$ 在 $X_j$ 上有速度上盖一。以下将每层的**低**谱投影在全空间补零。对任意实 $\ell$ 定义
$$
  \mathcal L_j(\ell)=
     \overline{\bigcup_{t>\max(0,-\ell)}
                   e^{it\mathcal D}\mathbf1_{X_j\le t+\ell}
                                      \mathcal K_j^{\oplus 2}} .
                                                                    \tag{2}
$$
所取子空间随 $t$ 递增，也随 $j$ 递增。且
$$
          e^{is\mathcal D}\mathcal L_j(\ell)=\mathcal L_j(\ell-s)
                                            \qquad(s\in\mathbb R).
                                                                    \tag{3}
$$
关键为
$$
         \boxed{\quad
             \mathcal L_\infty(\ell)
                       =\overline{\bigcup_{j<\infty}\mathcal L_j(\ell)} .
                   \quad}                                          \tag{4}
$$
验证第二槽。若 $u$ 属于 $\widetilde\Lambda\le r$，给任一 $\epsilon>0$，先用 $M w$，$w\in\operatorname{Dom}M,\ \Lambda\le r+\epsilon$ 逼近。用宽度 $\epsilon$ 的偶光滑余弦卷积在一阶图内逼近 $w$，其卷积算子从普通范数到一阶图有界。按 12 稠密性，在卷积前作有限角带、长度 $\le r+2\epsilon$ 的普通逼近。于是 $u$ 可用某层 $\widetilde R_j\le r+3\epsilon$ 的向量逼近。第一槽直接用 12 稠密。故 (2) 的左侧包含于所有有限层在 $\ell+3\epsilon$ 的低谱闭并。由 (3)，此闭并关于门槛强连续，因其投影均为一份固定投影的强连续酉共轭。送 $\epsilon\downarrow0$ 得 (4)。这一论证允许第二份长度上有固定门槛原子，不在随时间趋于无穷时取统一的自旋上限。

## 消去余弦因子

固定 $1\le j<\infty$，记 $C_j=1-S^2/j^2$ 在 $\mathcal K_j$ 上使用，在两槽相同。12 的降阶式及与 $M$ 对易给
$$
       C_j(1-\cos(\tau\mathcal D))
                         \mathcal L_j(\ell)
                         \subset\mathcal L_{j-1}(\ell+\tau)
                             \qquad(\tau>0).
$$
确实两槽均只见 $\cos(\tau M)$，第一槽在任意 $r$ 从 $R_j\le r$ 送到 $R_{j-1}\le r+\tau$。第二槽先对 $M w$ 用第一槽结论，保质量一阶域，按定义取闭包和右极限。最后与 $e^{it\mathcal D}$ 交换，取 (2) 的闭并。

对 $v\in\mathcal L_j(\ell)$，$y=C_j v$ 位于低一层的整个双份空间。由 (3)，
$$
         (1-e^{i\tau\mathcal D})^2 y
                      \in\mathcal L_{j-1}(\ell)\qquad(\tau>0),
$$
因为左侧是 $-2e^{i\tau\mathcal D}(1-\cos(\tau\mathcal D))y$。对 $\tau\in[0,T]$ 作 Cesàro 平均。两种非恒定指数的平均强趋零，使用 $M$ 无核。因此
$$
            \boxed{\qquad C_j\mathcal L_j(\ell)
                               \subset\mathcal L_{j-1}(\ell).\qquad} \tag{5}
$$
同一论证在有限时间的初始低谱上没有 (3)，不能在那里直接取消余弦。

$\mathcal L_{j-1}(\ell)$ 包含在 $\mathcal L_j(\ell)$，故由 (5) 在低层约化自伴 $C_j$。$C_j$ 在低层可逆且逆有界，所以对每个 $v\in\mathcal L_j(\ell)$，其 $|S|<j$ 的投影仍在 $\mathcal L_{j-1}(\ell)$。从而
$$
       \mathcal L_j(\ell)
          =\mathcal L_{j-1}(\ell)\oplus
             \big(\mathcal L_j(\ell)\cap\{|S|=j\}^{\oplus 2}\big).
$$
用 (4) 得 $\mathcal L_\infty(\ell)$ 的投影在 $\mathcal K_j^{\oplus2}$ 上恰为 $\mathcal L_j(\ell)$ 的投影。这是两份空间上的算子等式。

## 回到单支

各层的高谱投影在 (2) 的极限均强收敛至本层 $\mathcal L_j(\ell)$ 的正交补投影。将 $v$ 放入 $(v,v)/\sqrt2$，按[普通时间稿末段](length.md)消去两支交叉项即可得 (1) 首行。也可直接注意到，有限时刻两层低投影的差是正交投影，在 $(v,v)/\sqrt2$ 上共轭后的范数趋零。其第一槽恰为 (1) 末行中的差作用于半波再除 $\sqrt2$。由嵌套和真长度前沿结论即得首行。反向用 $(v,-v)/\sqrt2$，门槛变动用 (3) 和单调夹逼。

**剩余问题。** 在零静止自旋上，$R_0$ 的低谱已有 06 短带的统一磁首项。现在固定偏移的大时间读数也完全相同。二者之间仍需排除前沿投影在单磁部分的核及整锥模流的混合。

[dense]: ../../20261212-ising-12-scale-flow/finite.md
[lower]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[match]: ../../20261211-conformal-locality/horizon/match.md
