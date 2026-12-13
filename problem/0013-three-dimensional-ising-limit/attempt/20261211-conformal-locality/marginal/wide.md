# 质心窄窗只须半阶转动图

Lacia。采用[小角窗消去 (3)–(6)](offaxis.md)及 02 [任意横窗 (1) 主证][profile]的候选前提。$X$ 是三维临界最近邻自由态的任一实际磁切线，$u=J_X[(m^2+z)^{-j}]$，正整数 $j$ 固定，$z$ 在固定正紧段。$M,S$ 为输出质量及静止自旋，$\mathcal J=MS,\ D_L=(1+M^2/L^2)^{1/2}$。设 $g$ 为固定 Schwartz 测试，其 Fourier 支撑紧且离零。置 $L\ge2$，
$$
          F_L=L^{-1}G(g(Lx)),\qquad
          a_L^2=E\,p\big((1+L^2x^2)^{-2}\big),\quad
          EF=\langle u,F u\rangle .
$$
这里沿用 $G(g)=p(g)$ 的记号。以下只在单磁波上证明。

## 两个估计

任给 $\epsilon>0$，存在 $e>0$，使
$$
    \boxed{\qquad
      \big\||\mathcal J|^{1/2+e} F_Lu\big\|
        \le C_{\epsilon,g} L^{-1/2+\epsilon} a_L^{1-\epsilon}.
      \qquad}                                                       \tag{1}
$$
只需 $0<\epsilon<1/2$。固定乘子下形如 $L^C$ 的横窗图代价不妨留到插值。关键是有某个与 $\epsilon$ 无关的 $\tau>0$，对任意 $\kappa>0$，
$$
    \boxed{\quad
       \|\mathbf1_{\{|\mathcal J|>L^{1+\kappa}D_L^2\}} F_L u\|
                          \le C_{\kappa,g} L^{-1-\tau}.
           \quad}                                                   \tag{2}
$$
仅用普通角零点无法在 $M\gg L$ 给这个截断。证明将对固定横位置的反向导数用于**大角**，再在补偿档利用高质量导数。

## 远角带

先用[小角稿](offaxis.md)的消矩单磁输入。$g$ 的 Fourier 支撑在 $c<|k|<C$，因此取外横积分时只保留 $k$ 在 $c' L\le|k|\le C'L$，乘一枚光滑平台即可。这里先留 $M\le L^d$，$d$ 为任意固定常数，去掉的部分可在最后用质量一阶图付款。真实横位置 $y$ 积分只取 $|y|\le L^{-1+\kappa/2}$，代价为任意逆幂，因为 $|g(Ly)|$ 快降。严格的次序是先用全剖面取得外横平台，再将远端尾从该积分中去掉，尾项按横变换的一次范数和固定阶负图计算均可，若需用光滑截断。乘上固定大端截断后亦可先用[调制稿 (4)](carrier.md)再去远端。

在所用 $k$ 段， $a\asymp A$，$A\gtrsim L^2$，$V=k\partial_b+a\partial_k$，$B_k=2\mathcal J/(M^2+k^2)$。在 (2) 的带内
$$
    |B_k|\gtrsim L^{-1+\kappa},\qquad
    |V^m B_k|\le C_m |B_k|(A/L)^m .
$$
故对充分大的 $L$ 有 $|B_k-y|\ge |B_k|/2$。照小角稿 (4)–(6)，分母 $a(B_k-y)$ 的倒数和外窗仍可作任意次分部。每次只多付
$$
          C\left(\frac{1}{L|B_k|}+
                         \frac{|y|}{A|B_k|}\right)
                                         \le C L^{-\kappa}.
$$
此处若 $\kappa\ge1$ 可先缩小。以足够小的 $n=L^\rho$ 做磁点近似，照该稿先定次数后选 $\rho$，得到任意预定逆幂的输出。此证明对 $g$ 的正负频段可分别做，亦可同时做。核 $b'\exp(-ik'y)c_T$ 上 $b'\gtrsim L^2/A$，不用对低横频在 $b'=0$ 作任意次求导。

去中心和参数补偿沿用小角稿末节。在第 $R=2^i\le\sqrt L$ 档，新的频率 $L'=L/R$，新的 $\mathcal J'=\mathcal J/R$，新的 $D'_{L'}=D_L$，所以 (2) 的下端为 $L' L^\kappa(D'_{L'})^2$。仍有上段的任意指定逆幂，横窗尺度和频率互逆。$R>\sqrt L$ 只用 $F_L$ 的 $O(L^{-1})$ 有界性，得 $O(L^{-1-j+\delta_+/2})$。在未作补偿的原波上，$M>L^d$ 的尾为 $O(L^{-d})$，见下段。于是 (2) 成立，可取 $\tau=3/4$。

## 正图和插值

由概率 Cauchy 和质量梯度，
$$
          \|D_L F_L u\|\le C_g L^{-1} a_L .
                                                                    \tag{3}
$$
普通范数只需 $|g|^2\lesssim(1+x^2)^{-2}$。一阶图对实虚部分别使用
$$
 \|M F_Lu\|^2=\Re\langle M^2u,F_L^2u\rangle
                        + E\operatorname{Var}_p(g'(Lx)).
$$
对 $j\ge2$ 首项至多 $C_g L^{-2}$，$j=1$ 时用 02 [单磁源 (2)][source] 的证明，源项为 $F_L(\delta_0)^2\langle\Phi,u\rangle=O(L^{-2})$。可将 $F_L$ 扣去 $g(0)/L$ 再处理。这里 $a_L\gtrsim1/h_X(L)\gtrsim L^{-\delta_+}$，因为在 $\Lambda\le c/L$ 有 $p(|x|\le1/L)\ge1-c^2$，由 02 [无自旋限制短带 (1)][uniform] 对偶式，$u$ 在此短带的范数 $\gtrsim1/h_X(L)$。具体 $u$ 的磁接触 $\int(m^2+z)^{-j}d\rho_X(m)$ 一致正，质量二幂求和的误差为 $O(L^{-\eta}/h_X(L))$，$\eta$ 取足够小。有限 $L$ 可由单调性调整。因此首项在 (3) 中可吸收。

02 任意横窗主证取 $r=1/2$，对 $D=(1+M^2)^{1/2}$ 有某一固定的 $C_0$ 使
$$
     \|D^{-1/2}\mathcal J F_Lu\|+
                   \|D^{3/2}F_Lu\|\lesssim_g L^{C_0}.
$$
因而 $\||\mathcal J|^{3/4}F_Lu\|\lesssim_g L^{C_0}$。在 (2) 的补带有 $\||\mathcal J|^{1/2} F_Lu\|\le L^{(1+\kappa)/2}\|D_L F_Lu\|$，但还须在 (2) 的带取得相同精度，不能直接用这个多项式上盖和 $L^{-1-\tau}$ 插值。下段单独处理这种损失。
## 只把普通误差用于可任意升阶的部分

将补偿尾的起点改为 $R>L^{9/10}$。在此前仍有 $L'\ge L^{1/10}$，故 (2) 的证明对所有此前的固定消矩波可取任意预定逆幂，所用大端 $L^d$ 至多是 $L'$ 的固定幂。现在对补偿尾的**整个** $|\mathcal J|^{3/4}$ 图求和。在换单位后，未乘 $1/L$ 的窗是 $g((L/R)x')$。直接用 02 任意横窗 (2)–(3) 的消矩波估计，$\mathcal J'$ 的 $3/4$ 阶只付 $C\max(1,L/R)^4$。在 $L/R\ll1$ 时 Fourier 支撑落在规定的小邻域，可先把基窗缩小固定倍，再取其 (3) 的伸缩。两端之间只需固定半范数。换回得图尾至多
$$
   \frac C L\sum_{R>L^{9/10}}
        R^{-2j+\delta_++3/4}\max(1,L/R)^4\ \lesssim L^{-3/2}.
                                                                    \tag{4}
$$
这里按二幂求和，$2j-\delta_+-3/4>1$。因此对完全去掉此尾的波仍有前述固定多项式 $|\mathcal J|^{3/4}$ 上盖。

先令 $d$ 充分大，使普通质量一阶图的 $L^{-d}$ 误差可付该多项式插值所需次数。去掉补偿尾后仍可这样做，因为该尾的质量一阶图一致有界，由 $\sum_R R^{-2j+\delta_+}(R/L+1)<\infty$。在 $M\le L^d$ 用重新分界的 (2) 证明，包括参数近似单位的普通误差，取 $O(L^{-J})$，$J$ 也充分大。只在**原波减去 (4) 尾**上插值，故高图的多项式阶数不依赖消矩或近似单位的精度。取回 (4)，在 (2) 的带中 $|\mathcal J|^{1/2}$ 图可压在 $C L^{-1}$ 内。与 (3) 合并得
$$
       \||\mathcal J|^{1/2} F_Lu\|\lesssim_\kappa
                                   L^{-1/2+\kappa/2} a_L .
$$
再与 $3/4$ 阶图插值，先取 $\kappa<\epsilon$，再取 $e$ 充分小，因 $a_L$ 一致有上界，得到 (1)。

[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[source]: ../../20261211-ising-c4-02-entropy/front/variance.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
