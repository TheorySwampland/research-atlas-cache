# 单磁内部长度带的精确支撑

采用[短长度标量 (1)–(6)](germ.md)的实际切线和全部候选前提，特别假定该稿的局部质量偶解析 (1)。另用 t16w [磁质量和余弦支撑 (1)–(2)][mass]、12 [谱上端三角式 (1)–(4)][triangle]与[单向稠密 (1)][sharp]。$J$ 是单磁内部等距嵌入，已知 $JJ^*$ 约化 $\Lambda$。记 $L=J^*\Lambda J$，这是在单磁内部质量空间上的非负自伴算子。定义
$$
 \begin{aligned}
    \mathcal P_r^\circ
      &=\{\varphi|_{\mathbb R_+}:\varphi\text{ 实轴上是偶 Schwartz 函数},
                      \ \operatorname{supp}\widehat\varphi\subset[-r,r]\},\\
    \mathcal P_r
      &=\bigcap_{u>r}\overline{\mathcal P_u^\circ}^{\,L^2(d\rho)} .
 \end{aligned}
$$
函数允许复值。则
$$
      \boxed{\qquad
                  \mathbf1_{L\le r}L^2(d\rho)=\mathcal P_r
                                     \qquad(r\ge0).
              \qquad}                                               \tag{1}
$$
特别右侧取所有严格较宽带的交，没有在物理质量测度上额外要求密度或采样不等式。由磁余弦支撑已知右侧包含于左侧。下证另一侧。

## 将质量的虚移与能量的虚移分开

取 $v\in\mathcal B_\lambda$，普通空间角为 $j$，先设在各阶物理能量域中。写 $n=|j|$，单磁波表示为
$$
       (p_1+i\operatorname{sgn}(j)p_2)^n F_j(m,E) .
$$
由[短长度稿](germ.md)，$F_j(z,E)$ 是偶于 $z$ 的二元整函数，增长至多 $C_{v,j} e^{C_\lambda\sqrt{|z|+|E|}}$。本节把上盖加强为
$$
        \boxed{\quad
         |F_j(z,E)|\le C_{v,j}\exp\left(
                2\sqrt\lambda\,|\Im\sqrt E|+C_\lambda\sqrt{|z|}\right)
                                         \qquad(z,E\in\mathbb C).
                   \quad}                                           \tag{2}
$$
平方根只取虚部的绝对值。第一项的系数需保留。

在物理质量上，02 [全角 Hankel (3)][angle]中两份角差都为 $n$，最高项与 12 [球面稿][sphere]的估计相同，故
$$
       |F_j(m,E)|\le C_{\lambda,n}
                 e^{2\sqrt\lambda\,|\Im\sqrt{E-m}|}\,D_j(m),
                    \qquad D_j\in L^2(d\rho).
$$
取逆核 $J_{2n}(2\sqrt{h(E-m)})/(E-m)^n$，用 Bessel 在 $[-1,1]$ 上的积分式即得，$h\le\lambda$。由
$|\Im\sqrt{E-m}|\le|\Im\sqrt E|+\sqrt m$
可把物理质量的增幅限于 $e^{2\sqrt{\lambda m}}$。

固定复 $E$，取[短长度稿 (3)](germ.md)的同一 $\chi_T$，$r=T^{-1/2}$。在 $m$ 上有
$$
               m\longmapsto \chi_T(m) F_j(m,E)\ \in\ \mathcal P_r^\circ .
$$
说明其 Fourier 支撑。固定 $T$，$\chi_T$ 是紧频 Gevrey 窗的变换，故在复平面
$$
       |\chi_T(z)|\le C_T \exp(r|\Im z|-c_T |z|^\alpha).
$$
可在 Fourier 原像上分部 $k$ 次，用 $C_T^{k+1}(k!)^{1/\alpha}$ 的导数上盖和 $|z|^{-k}$，再优化 $k$。因 $\alpha>1/2$，已知二元整函数的原始增长上盖足够，复移线得支撑。物理质量估计给
$$
       \|J[\chi_T F_j(\cdot,E)]\|
          \le C_{v,j}\exp\left(
                   2\sqrt\lambda|\Im\sqrt E|+C_\lambda\sqrt T\right)
$$
如该稿对 $p=0$ 的实轴估计。由右侧已知包含，这枚波有真实长度不超过 $r$、静止自旋零。故可再用[短长度稿 (1)](germ.md)，所得全纯函数由唯一性恰是 $\chi_T(z) F_j(z,E)$。在 $|z|<T$ 上除去窗，用 $2^{\lfloor\sqrt T\rfloor}$ 的代价，再取与 $1+|z|$ 可比的充分大 $T$，即给 (2)。这里第二次应用偶解析假设，若仅在该稿的球面提取向量上有假设，尚须加上对本节这些单磁窗的同一上盖。

## 联合 Fourier 圆盘

$\mathcal P_r$ 递增、从右连续，随 $r$ 无穷穷尽单磁内部空间，最后一点由偶 Schwartz 函数的稠密性及在 Fourier 端去截断可得。令 $L_0$ 为相应谱算子。在一根正光轴的适配表示中写
$$
      Q_0=b(Y^2+L_0^2),\qquad
      b=(E-p_1)/2,\quad k=p_2,\quad Y=i\partial_k .
$$
只在单磁空间读。先证明
$$
           \Pi_\sigma\mathcal B_\lambda
                      \subset\mathbf1_{Q_0\le\lambda}\mathcal H_\sigma .
                                                                    \tag{3}
$$
在固定 $b>0$ 上以复 $z,u$ 替换实质量和横动量，令
$$
    E=b+\frac{z^2+u^2}{4b},\qquad p_1=E-2b,\quad p_2=u .
$$
由 $|\Im\sqrt E|\le |(\Im z,\Im u)|/(2\sqrt b)$ 和 (2)，单磁波有上盖
$$
      C_{b,v,j}(1+|z|+|u|)^{2n}
             \exp\left(\sqrt{\lambda/b}\,|(\Im z,\Im u)|
                              +C_\lambda\sqrt{|z|}\right) .
$$
乘两枚 $\chi_0(\delta z),\chi_0(\delta u)$，其中 $\chi_0$ 如短长度稿的 Fourier 原像支在单位区间、零点值一，$\delta>0$。如上节的 Gevrey 上盖，乘积在实面 Schwartz，二维 Fourier 支在半径 $\sqrt{\lambda/b}+\sqrt2\delta$ 的圆盘。具体将圆盘外的任意小紧支光滑测试沿分离法向移线，磨光负责平方根增长，余下严格线性指数可送趋零。

先只取横动量的 Fourier，再固定实横位置 $Y=y$，这时质量变量是偶 Schwartz 函数，其一维 Fourier 支在圆盘的相应弦上。这正给 $L_0^2+y^2\le(\sqrt{\lambda/b}+\sqrt2\delta)^2$ 的谱支撑。由于物理质量只在此步把 Schwartz 函数限制到 $d\rho$，不假设它为 Lebesgue 密度。对几乎每个固定 $b$，两窗在真实 $L^2(d\rho\,dk)$ 中可由支配收敛去掉，得 (3) 的固定角版本。在各普通角下门槛相同，先求和，再以[物理能量传播 (3)](tube.md)的小余量磨光和强极限去掉域要求，得 (3)。这里 $Q_0$ 不必保持普通角。

## 用大推进消去另一向门槛

令 $v\in\mathcal H_\sigma\cap\mathscr B$，记 $a=q_v(n)$、$a'=q_v(-n)$ 为这一轴及反轴的真实上谱端。取将 $b$ 改成 $s b$ 的推进 $v_s$，$s>1$。按[光锥边界 (5)](../sphere/indicator.md)，
$$
           v_s\in\mathcal B_{s a+a'/s}.
$$
因单磁适配标架只有外部 $b$ 的伸缩，$Q_0$ 上端也按 $s$ 变化。故 (3) 给 $v$ 的 $Q_0$ 上端至多 $a+a'/s^2$。令 $s\to\infty$。反向上端比较由 $\mathcal P_r\subset\mathbf1_{L\le r}L^2(d\rho)$，故两上端相等。

由 12 [单向稠密 (1)][sharp]和已证的单磁约化，真实单根低谱可在磁空间内用上述向量逼近。具体先在全空间取共同有限上端且本根在给定门槛以下的逼近，再用[短长度稿 (2)](germ.md)投回单磁。于是 $Q_0$ 和 $Q_n$ 在单磁上的低谱空间全部相等。按 $b,Y$ 的适配表示，得到 $L_0=L$，例如取一次正热时的指数，在几乎每个 $b,y$ 上消去公共正因子 $e^{-b y^2}$，再作单射谱演算。这就证明 (1)。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[angle]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[sphere]: ../../20261212-ising-12-scale-flow/legendre.md
