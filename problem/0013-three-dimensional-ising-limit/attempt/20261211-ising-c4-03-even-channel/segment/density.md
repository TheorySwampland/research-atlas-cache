# 自身采样点的小球密度至少接近对数增长

本端 ising-03，Lacia。2026-12-12 UTC。原题三维临界最近邻磁切线。用 08 [五分之六阶壳 (1)、(5) 与横移一致性](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#平移频带的一致性)、[纯奇异 (3)–(5)](../../20261211-ising-c4-08-even-spectrum/normal/singular.md#单窗的能量估计)和[有限窗的剖面型演算](small.md#短集合)的候选前提。08 两稿在此使用的本机 Git blob 分别为 b18ef61c、0624f7c8。本页不需要预先知道纯奇异性。下面用一枚位置平滑密度作随机截断，再将热方程耗散与同一壳估计相配。

## 结论

对每枚指定的实际切线，在满足上述输入的扇区内，内部位置测度 $\mu$ 的共同谱几乎处处，相应标量概率 $p$ 满足
$$
 \boxed{\qquad
  \text{对 }p\text{ 几乎每个 }x,\quad
   \lim_{r\downarrow0}
      \frac{p([x-r,x+r])}{r}
      \frac{(\log\log(1/r))^\gamma}{\log(1/r)}
                           =+\infty
                     \qquad\text{对全部 }\gamma>5/2 .
       \qquad}                                                       \tag{1}
$$
特别 $p$ 集中在一份依赖 $p$ 的 Borel 集上，对所有 $\gamma>5/2$，其 Hausdorff 测度在小半径规范
$$
                g_\gamma(r)=\frac{r\log(1/r)}
                                         {(\log\log(1/r))^\gamma}
$$
下均为零。这比纯奇异多给出对小球的逐点速率。没有排除无原子奇异概率，也没有得到严格小于一的 Hausdorff 维数。

在各单位中心窗内先读包含横移的完整位置概率 $\rho$。写 $\mathbb E$ 表对 08 稠密族中一枚固定带内单位向量 $z$ 的谱概率积分。对固定有界区间 $J$，$T\ge2$，$1\le L\le T$，有
$$
 \boxed{\qquad
  \mathbb E\int_J \mathbf1_{\{\exists\,0<r\le e^{-T}:
                             \ \rho([x-r,x+r])\le Lr\}}\,d\rho(x)
                              \ \le\ C_{z,J}(L/T)^{2/5}.
       \qquad}                                                       \tag{2}
$$
存在性事件可按完备化测度取，也可直接用下面可测的二进格事件给外测度上盖。常数依赖局域输入，不对任意单位向量一致。

## 热尺度

取 $0\le s<\infty$，$r=e^{-s}$。令 $h$ 为方差一的标准 Gaussian 密度，$h_r(t)=r^{-1}h(t/r)$，写
$$
 \begin{gathered}
    m(y)= (h_r*\rho)(y),\qquad
    q(y)=r\,\partial_y m(y),\qquad
    W(y)=((h''{}^2)_r*\rho)(y),\\
    H_y=r m(y),\qquad A_y=rq(y),\qquad
                       \omega(y)=(1+y^2)^{-1}.
 \end{gathered}
$$
下标 $r$ 在 $h''{}^2$ 上指将函数 $(h'')^2$ 作同一 $L^1$ 归一缩放。$H_y,A_y$ 为光滑剖面 $h((y-x)/r),h'((y-x)/r)$ 的读数，作为共同谱乘子均一致有界。对 $L\ge1$ 记
$$
  X_s(L)=\mathbb E\int\omega\,\mathbf1_{\{m\le L\}} W\,dy,\qquad
  Y_s(L)=\mathbb E\int\omega\,\mathbf1_{\{m\le 2L\}} q^2\,dy .
$$
在 $s\in[0,T]$ 的归一平均记为 $\bar X_T,\bar Y_T$。有
$$
                   \bar Y_T(L)\le C L/T .                          \tag{3}
$$
事实上 $\partial_s m=-r^2\partial_y^2 m$。取光滑 $\Psi_L$，在原点处函数和导数均为零，$0\le\Psi_L''\le1$，在 $[0,2L]$ 为一、在 $[3L,\infty)$ 为零。于是 $0\le\Psi_L(m)\le3Lm$，
$$
       \partial_s\int\omega\Psi_L(m)dy
            =\int \omega\Psi_L''(m)q^2dy
                        -r^2\int\omega''\Psi_L(m)dy .
$$
每个有界 $s$ 段上 $m$ 及其固定阶空间导数在一次范数和一致范数中有界，可先以大窗截断再作分部。两端的积分至多 $3L$，余项绝对值至多 $C Lr^2$，而 $\int_0^\infty r^2ds=1/2$。逐谱点已得 (3)，再作期望即可。

## 用壳估计控制低密度部分的采样

写 $K=K_*=\sqrt{2ab}$，固定正紧 $b$ 带，取上述 $z$。由 08 壳稿 (1) 及其横移一致性，对 $R\ge1$，$S=Rr^{-3/2}$ 有
$$
 \begin{aligned}
     \|\mathbf1_{\{K>S\}} K A_y z\|&\le C_z R^{-2/3}r^{-1/2},\\
     \|\mathbf1_{\{K\le S\}} K^2 A_y z\|&\le C_z R^{1/3}r^{-2}.
 \end{aligned}                                                       \tag{4}
$$
具体地，对紧窗按 08 纯奇异稿 (3) 求高低壳和；对 Gaussian 导数剖面用支在 $y+j+[-2,2]$ 的固定形状光滑单位分割，$j\in\mathbb Z$。各片在位置变量的二阶导数之 $L^2$ 范数总和至多 $C r^{-3/2}$，因 $|j|>3$ 的项有 $e^{-c j^2/r^2}$。故原估计在 $y$ 上一致。固定 $r,y$ 时这些乘子及一次变分导数均由紧窗和一致逼近，型演算亦可使用。

置 $\Gamma(V,U)=[V,[K^2,U]]/2$。因 $|h'|^2+|h''|^2\le C h$，有
$$
        r\Gamma(A_y,A_y)=W,\qquad
        r\Gamma(H_y,H_y)+r|\Gamma(A_y,H_y)|+W\le C m .
$$
取实光滑 $0\le\chi\le1$，在 $[0,1]$ 为一、在 $[2,\infty)$ 为零。定义
$$
                          B_y=A_y\chi(m/L).
$$
固定 $L,r$ 下 $m=H_y/r$，故可作有界读数上的光滑链式。对每个谱点，
$$
 \begin{aligned}
    r\Gamma(A_y,B_y)
       &\ge \mathbf1_{\{m\le L\}}W
                          -C |q|\mathbf1_{\{L\le m\le 2L\}},\\
    r\Gamma(B_y,B_y)
       &\le 2\mathbf1_{\{m\le 2L\}}W
                          +C L^{-1}q^2\mathbf1_{\{L\le m\le 2L\}} .
 \end{aligned}
$$
确实导数落在 $\chi$ 时，$H_y$ 的系数为 $(q/L)\chi'(m/L)$。第一行误差在 $\mathbb E\int\omega\,dy$ 下至多 $C\sqrt{Y_s(L)/L}$，用 $\int m\,dy=1$。

采用[短集合稿](small.md#短集合)的实极化，
$$
     \langle z,\Gamma(A_y,B_y)z\rangle
       =\Re\big(\langle K A_y z,K B_y z\rangle
                               -\langle K^2 z,A_y B_y z\rangle\big).
$$
同式两插槽都取 $B_y$，得
$$
 r\int\omega\|K B_y z\|^2dy
      \le 2X_s(2L)+C L^{-1}Y_s(L)+C_z r .
$$
这里 $A_y,B_y$ 的普通上盖一致，$z$ 在 $K^2$ 域，$\omega$ 可积。原交叉配对乘 $r\omega$ 积分后，含 $K^2z$ 项亦为 $O_z(r)$。另一项在 (4) 的 $S$ 处分带。低带两份 $K$ 都移到 $A_y$ 一端，用 $\int\omega\|B_y z\|^2dy\le r^2 Y_s(L)$。高带各留一份 $K$。合起来有
$$
 \begin{split}
   X_s(L)\le C_z\big[&
       R^{1/3}\sqrt{Y_s(L)}
       +R^{-2/3}\sqrt{X_s(2L)+L^{-1}Y_s(L)+r}\\
       &+\sqrt{Y_s(L)/L}+r\big].
 \end{split}
$$
按 (3) 作时间平均，Jensen 给
$$
  \bar X_T(L)\le C_z\left(
           R^{1/3}\sqrt{L/T}
          +R^{-2/3}\sqrt{\bar X_T(2L)+1/T}
          +1/\sqrt T\right).
$$
令 $\alpha=2/5$，$D=\sup_{L\ge1}(T/L)^\alpha\bar X_T(L)$。对每个固定 $T$ 它有限，$L>T$ 的贡献有统一上盖，因 $\int W=\|h''\|_2^2$。其余 $L$ 取 $R=(T/L)^{3/10}$。第一项成为 $(L/T)^\alpha$，第二项至多 $C(L/T)^\alpha\sqrt{D+1}$。故 $D\le C_z(1+\sqrt{D+1})$，从而
$$
                          \bar X_T(L)\le C_z(L/T)^\alpha
                                    \qquad(L\ge1).                  \tag{5}
$$

## 从卷积权到格质量

对每个 $s$ 用长 $r$ 的半开格，$I_i=[ir,(i+1)r)$，记 $p_i=\rho(I_i)$，$\omega_i=\omega(ir)$。定义
$$
  F_s(L)=\mathbb E\sum_i\omega_i\min(p_i,Lr),\qquad
  G_s(L)=\mathbb E\sum_i\omega_i p_i\mathbf1_{\{p_i\le Lr\}} .
$$
同样以横杠表 $[0,T]$ 平均。由按 $p_i/(Lr)$ 分带，
$$
                    F_s(L)\le G_s(L)+
                             \sum_{k\ge1} 2^{1-k}G_s(2^k L).
                                                                    \tag{6}
$$
下证 $\bar F_T(L)\lesssim_z (L/T)^\alpha$。令
$$
                 D_*=\sup_{L\ge1} (T/L)^\alpha\bar F_T(L)<\infty
$$
先只取固定 $T$。取充分大的常数 $A$，并令 $t_j=c_0 A e^{c_1 j^2}$，其中 $c_0,c_1>0$ 足够小。若一格 $I_i$ 对所有 $j\in\mathbb Z$ 都有 $p_{i+j}\le t_j Lr$，则对 $x\in I_i,\ |u|\le1/2$ 有
$$
          m(x+ru)\le C\sum_j e^{-c j^2}p_{i+j}/r\le AL .
$$
因 $|h''(u)|$ 在 $[-1/2,1/2]$ 上有正下界，且 $\omega(x+ru)\gtrsim\omega_i$，这些格对 $G_s(L)$ 的贡献至多 $C X_s(AL)$。确实在 $X_s$ 中展开 $W$，先对 $x$ 按 $\rho$ 采样再令 $y=x+ru$。余下的格若被某个 $j$ 检出，则其对 $G_s(L)$ 的贡献逐格至多
$$
       \omega_i Lr
              \le C(1+j^2)t_j^{-1}
                          \omega_{i+j}\min(p_{i+j},t_j Lr).
$$
因 $r\le1$，权的比值有上式的统一控制。取 $A$ 足够大使 $t_j\ge1$。故
$$
           G_s(L)\le C X_s(AL)+
                             C\sum_j(1+j^2)t_j^{-1} F_s(t_j L).
$$
平均后用 (5) 和 $D_*$，再代 (6)。由于 $\alpha<1$，有
$$
                D_*\le C_z A^\alpha+C' A^{\alpha-1} D_* .
$$
常数与 $T,A$ 无关。选足够大的固定 $A$ 吸收，得到
$$
                        \bar F_T(L)\le C_z(L/T)^{2/5}.             \tag{7}
$$

## 同时控制全部更小半径

对长为 $2^{-n}$ 的二进格另写 $F_n^{\rm d}(L)$，定义同 $F_s$。若 $2^{-n}\le r=e^{-s}$，则
$$
                         F_n^{\rm d}(L)\le C F_s(L).
$$
确实把每个细格按所交粗格拆开，$\min(a+b,c)\le\min(a,c)+\min(b,c)$。落在同一粗格的这些片的总和至多为该格质量，亦至多为 $3Lr$，因为相交的细格数至多 $2^n r+2$。相交两格的权可比。故 $n=\lceil T/\log 2\rceil$ 时，由 (7)
$$
                  F_n^{\rm d}(L)\le C_z (L/T)^{2/5}.
$$
每个第 $n$ 代母格内，从该代起第一次满足 $\rho(I)\le 2L |I|$ 的后代格互不相交。因此停止格的总质量不超过母格质量，亦不超过 $2L$ 乘母格长度。若某个 $r\le e^{-T}$ 有 $\rho([x-r,x+r])\le Lr$，则取 $2^{-j}\le r<2^{1-j}$，有 $j\ge n$，且含 $x$ 的第 $j$ 代格满足停止条件。对交于 $J$ 的母格，$\omega_i$ 有共同正下界。故 (2) 左侧至多 $C_J F_n^{\rm d}(2L)$，证毕。

取 $T=2^k$，$L=2^k/k^{\gamma'}$，$\gamma'>5/2$。由 (2) 的可和性，对 $\mathbb E$ 的位置概率几乎处处、再按 $\rho$ 采样几乎处处，所有充分大的 $k$ 都不会发生该事件。在 $2^k\le\log(1/r)<2^{k+1}$ 上比较，即得 (1) 所要求的每个 $\gamma>\gamma'$。用可数个有理 $\gamma'$ 与可数个有界区间 $J$ 即可。这里性质是共同谱上的零集断言，故从带内稠密族传到全部向量，再用可数正紧 $b$ 带穷尽。它在共同横移和位置的固定正伸缩下不变。于是可去掉 $Y$，按 02 [有限中心窗换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)，由单位窗几乎每处回到最初指定的切线。没有把 (2) 中的定量向量常数作为这一传递的输入。

最后对每个满足 (1) 的点集及每个 $D>0$，可在任意小半径内以满足 $p([x-r,x+r])>Dg_\gamma(r)$ 的球覆盖。按五倍覆盖引理取不交子族，五倍球覆盖原集。小半径时 $g_\gamma(10r)\lesssim_\gamma g_\gamma(r)$，故总覆盖代价至多 $C_\gamma/D$，送 $D$ 到无穷即得所说的零测集。可取 (1) 的满测 Borel 集，例如先只读二进半径再用单调性。此处并未要求这些集对不同谱点相同。
