# 弱零下界的版本及缩短长度的紧性

Lacia，ising-max-02。题定三维最近邻单位耦合、精确临界、零场、无限自由态的一切实际切线。这里接入同时工作稿的候选结论，未作全链复核或 Lean 验收。

## 接入版本

* t16w [两自由轴 (1)、(4)][two]、[三段 (1)–(3)][third] 同 02 [两处定位](pair.md)（eff55019）的前件。
* 03 的 [有限条带及整楔正规 (1)、(4)][normal]、[正规补 (1)][singular] 与 02 [单边版本 (1)](normal.md)（156650f6）只用右中心的一侧。若统一严格化失败，则在 $N\mathcal F$ 内有 $h\le1+\epsilon$ 的单位波，局部及远负两份额均在 $[1/16,3]$，允许每个 $\epsilon>0$ 换超积。
* 03 [空环 (1)–(4)][ring]、[两份额 (1)–(4)][share]（db2ac892）与 t16w [第一腿 (1)、(6)][join]（07a1d376，Git blob 6251748357ef）以第一腿真二次矩传递及 02 [原网严格余量 (2)](../beam/strict.md)给同一 $N\mathcal F$ 上 $h\ge1+c_*$，$c_*>0$ 共同。03 [合式 (4)][bound]（47e4d539，Git blob 7827725749a6）遂给[计数 (1)–(2)](volume.md)可用
  $$
                      \lambda_*=1/2+\kappa,\qquad \kappa>0 .        \tag{1}
  $$
  仅对内部强副本的**正交补**，不指定 $\kappa=c_*$。

因此 beb99bac 的[计数](volume.md)、[热紧性](compact.md)、[有限独立张量](spin.md)均可在上述前件下跨过应力所在端点。本页后文不需要另一中心同时在正规支撑。

## 从正宽真支撑到点源

在上述模型取 $X_i\to_\omega X$，$\rho_i\downarrow_\omega0$。若 $w_i$ 为普通内部波，满足
$$
     L_i(\rho_i)w_i=w_i,\qquad
     \|E_i(u)w_i\|\le C(1+u)^\sigma\quad(u>0),\qquad
                 0\le\sigma<\lambda_* ,
$$
则有一枚 $w\in\mathcal I_\sigma(X)$，对每个连续快降窗 $f$ 有
$$
                  f(M_i)w_i\longrightarrow_\omega f(M)w
                       \quad\text{内部强收敛}.                       \tag{2}
$$
允许改用各阶紧光滑窗。证明用[热紧性 (1)–(2)](compact.md)。对每个固定 $s\ge1$，原列 $W_{i,s}$ 的余弦时间第 $j$ 片在 $\Lambda_i\le \rho_i+(j+2)/s$。先取超滤，故 $s\rho_i\le1$，正权后仍有一致 $C s^\sigma$ 上盖。先固定 $r,s$ 传递，再令 $s$ 增至无穷，得到强极限。每份原像时间宽 $t$ 的余弦窗产物支在 $\Lambda_i\le t+\rho_i$，取极限得到点源条件。若只用固定 $|S|\le j_0$ 的输入，(2) 对任意固定多项式上盖成立且不需 (1)。此时用偶 Schwartz 余弦紧支窗，质量图光滑，长度、自旋均有限，按 03 [有限角预紧 (1)–(2)][finite]（Git blob fdfa5d01d332）给强极限。可在每个有限质量带取一枚不为零的这样的窗，再以连续截断恢复相容性及上盖。固定镜反射字符、翻号、固定自旋带均能传递。

[two]: ../../20261211-conformal-locality/beam/two.md
[third]: ../../20261211-conformal-locality/beam/third.md
[normal]: ../../20261211-ising-c4-03-even-channel/lane/normal.md
[singular]: ../../20261211-ising-c4-03-even-channel/lane/singular.md
[ring]: ../../20261211-ising-c4-03-even-channel/lane/ring.md
[share]: ../../20261211-ising-c4-03-even-channel/lane/share.md
[join]: ../../20261211-conformal-locality/beam/join.md
[bound]: ../../20261211-ising-c4-03-even-channel/lane/bound.md
[finite]: ../../20261211-ising-c4-03-even-channel/wing/internal.md
