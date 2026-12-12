# 复频率切口与单磁两侧角通量取等

Lacia，ising-max-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线与增广网，去真空。采用 t16v [移动带两岸 (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)、[反向支撑 (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/return.md)、[延迟 (1)–(3)](../../20261211-tangent-uniqueness/shell/arrival/delay.md)（`ede363bd`），t16y [缩盘测试 (2)](../../20261211-scale-rigidity/traceprobe/width.md)（`468e2cc0`）、[普通平移 (3)–(4)](../../20261211-scale-rigidity/traceprobe/tube.md)（`ca6ada9b`）和所列候选前提。与 t16v 讨论，他提出在 $E-z^2$ 取 Stieltjes 核及先把零点移开的办法。本页直接用两端平坦的切口函数，给出全部普通角的共同证明。上半面 $U$ 对应主支 $F=\sqrt{E-M}$，另一支 $\sqrt{E+M}$ 保留收缩，不要求其移动带投影保范数。

## 结论

用单磁质量测度 $d\nu=2\pi d\rho_X$，能量及角度测度取 $dE\,d\varphi/(2\pi)$，静止自旋 $j=0$，$a=\sqrt{2M}$。在[两侧角通量 (1)](flux.md)的 $\ell=-m$ 行写 $U_\ell$，$l=|\ell|$。限制输入为单磁质量行。此处即使 $\rho_X$ 奇异也适用。下述上半面极限在每条实际切线上成立，
$$
    \boxed{\qquad
      \lim_{l\to\infty} U_{\pm l}(w)^*U_{\pm l}(z)=1
                          \quad(\Im w,\Im z>0).
          \qquad}                                                  \tag{1}
$$
这是把两端都压到单磁列后的强极限。因而在单磁列上，[两侧角通量 (2)](flux.md) 精确为
$$
       W_\epsilon(w)^* W_{\epsilon'}(z)
           =\mathbf1_{\epsilon=\epsilon'}\frac{i\,a}{z-\bar w}.
                                                                    \tag{2}
$$
特别两份 $e^{izu}\sqrt a f$ 的像给从两份**完整正半轴** $L^2(du;L^2(d\nu))$ 正交和进入移动带输出的等距，不要求满射。没有得到原物理空间每条光荷彼此对易，也未从 (1) 推出有限角上的 $|D|=1$。

## 试探与实边等式

取下列函数的有限复线性组合，在去负实轴的平面取主支，
$$
          f(q)=q^{\gamma-i\xi}\exp(-c q^\delta-d q^{-\delta}),\qquad
          c,d>0,\quad 0<\delta<1/2,\quad \gamma,\xi\in\mathbb R .
$$
任一固定阶导数在两岸至零和无穷都快于任意幂，因 $\cos(\delta\arg q)\ge\cos(\delta\pi)>0$。后面的证明只需 $f$ 在切平面全纯、在开负轴两岸分别光滑且各阶导数在两端一致快于任意幂。上述函数限制到正质量后在 $L^2(d\nu)$ 稠密。固定一个 $d>0$ 再取全部 $c>0$，用任一正指数阻尼后有限测度的 Laplace 唯一性即可。记 $f_\sigma(M)=f(-M+i\sigma0)$，$\sigma=\pm1$。两者属于 $L^2((1+a^{-1})\,d\nu)$。

对几乎处处实 $r$，令 $V_\ell(r)$ 为 t16v 反向稿中另一支在第 $\ell$ 行的收缩，把负半轴开方的相位吸收，输入取原角振幅。即对物理单磁振幅 $e^{i\ell\varphi}v(M,E)$，
$$
 \frac{k_v(r)}{\sqrt{2r}}
  =U_\ell(r)\left[
      \left(\frac{r-ia}{\operatorname{sgn}(r)\sqrt{r^2+a^2}}\right)^l
                         v(M,r^2+M)\right]
   +V_\ell(r)\left[\mathbf1_{a<|r|}v(M,r^2-M)\right].
$$
根号从下半面取边值。两项正交，$V$ 可在未用的输入段取零。则
$$
 \boxed{\begin{gathered}
     k_{\ell,f}^-(r)=U_\ell(r) f+
         V_\ell(r)\left[
          \mathbf1_{a<|r|}
            \left(\frac{|r|-a}{|r|+a}\right)^{l/2}
                      f_{\operatorname{sgn} r}(M)\right],\\
     \operatorname{supp}\widehat k_{\ell,f}^-
                   \subset(-\infty,0].
 \end{gathered}}                                                     \tag{3}
$$
Fourier 核为 $e^{-isr}$。下面给出构造和边值证明。关键是先用物理角多项式，再除去它在 $F$ 支的**完整因子**。

## 恰到临界虚高的移线

在下半面 $z=x-iy$，$y>0$，以 $\xi\in\mathbb R^2$ 为辅助平面的坐标。置
$$
      q=\xi\cdot\xi-z^2,\qquad
      A_z(\xi)=\frac{f(q)}{(z-i\sqrt{2q})^l} .
$$
对实 $\xi$ 它是径向 Schwartz 函数。令 $b=|\operatorname{Im}\xi|\le y$，$\xi=u+i v$。则
$$
     \Re q=|u|^2-x^2+y^2-b^2,\qquad
     \Im q=2(u\cdot v+xy).
$$
若 $\Im q=0$，有 $|u|\ge |x|$，从而 $\Re q\ge0$。在 $b<y$ 内严格为正。在 $\Re q<0$ 时，$\Im q$ 与 $x$ 同号，故 $|z-i\sqrt{2q}|\ge |z|$，且由两分量同向也支配 $\sqrt{2|q|}$。在 $\Re q\ge0$ 时，$\Re\sqrt{2q}\ge |\Im\sqrt{2q}|$，故由虚部及三角不等式仍有
$$
            |z-i\sqrt{2q}|\ge c_0(|z|+\sqrt{|q|}).
$$
所以 $A_z$ 在 $b<y$ 全纯，在闭管的 $q=0$ 处各阶导数都可补零。任意固定阶的实 Schwartz 半范数在 $|v|\le y$ 上由 $C(1+|z|)^N$ 控制。事实上 $|u|\le 3(1+|z|)$ 只付多项式及上述两端快降，外面 $|q|\gtrsim |u|^2$。这些估计亦适用于固定阶的 $z$ 导数。令 $y\downarrow0$ 得实轴边值，$q<0$ 时取 $\operatorname{sgn} x$ 所指一岸。在 $z=0$ 的联合零点仍由平坦性控制。

对辅助平面作 Fourier 变换，取 $\operatorname{Im}\xi=-y p/|p|$ 的移线，先从内侧趋近。任给多重指标 $\gamma$ 及 $N$，有
$$
        |\partial_p^\gamma\widehat A_z(p)|
          \le C_{\gamma,N}(1+|z|)^{B_{\gamma,N}}
                       (1+|p|)^{-N} e^{-y|p|}.                      \tag{4}
$$
对导数先乘 $\xi^\gamma$，然后移线分部即可。这里的 $p$ 是辅助 Fourier 变量，以下 $\mathbf p$ 才是物理动量。

## 变参数代入仍有下半面支撑

对径向 Schwartz 函数 $A$ 写 $v_A=(p_1+i\operatorname{sgn}(\ell)p_2)^l A(\sqrt E)\Phi$，$\Phi$ 为单磁质量常数列，零次取因子一。$A\mapsto v_A$ 从 Schwartz 空间到物理空间连续，因 $|\mathbf p|\le E$ 和质量累计的多项式界。若 $\widehat A$ 支在半径 $b$ 内，$v_A$ 的 $2\sqrt P$ 谱至多 $b$。这里 t16y 的纯时间轴版本取缩盘图的零次，或按其质量平方稿 (3) 省去质量因子，随后用普通平移不增共同谱门槛逐次乘物理动量。于是按 t16v 反向稿 (3)，
$$
       \operatorname{supp}\widehat k_{v_A}\subset(-\infty,b],
                  \qquad\|k_{v_A}\|_{L^2}\le2\|v_A\|.
$$
下半面延拓点值上盖为 $C y^{-1/2}e^{by}\|v_A\|$，由 Fourier 逆积分。考察对角取值
$$
                         K(z)=k_{v_{A_z}}(z).                       \tag{5}
$$
本式以分壳和定义。将 $\widehat A_z$ 按 $|p|$ 光滑径向分片，宽度 $h\le1$，第 $j\ge0$ 片支于 $[(j-1)_+h,(j+2)h]$，首片在原点光滑。逆变换记为 $A_{z,j}$。由 (4)，任意固定 $N$ 有
$$
  \|v_{A_{z,j}}\|
       \le C(1+|z|+h^{-1})^B(1+jh)^{-N} e^{-(j-1)_+hy}.
$$
固定 $h$ 即得 (5) 局部一致绝对收敛及全纯性。全纯性也可在每片以 $L^2$ 值全纯和有界点值复合。改变分片不改变和，因为可取公共细分，两种分片固定后每片只与有界个另一种片相交。按点取 $h=(1+y)^{-1}$，余下指数至多 $e^3$，故
$$
                   \|K(z)\|\le C y^{-1/2}(1+|z|)^B .
$$

说明 (5) 的实边确为上面给出的**逐参数**表达式，避免在任一零测对角上认同两个 $L^2$ 代表。先在 $0<y\le1$ 取 $h=1$。固定紧实区间 $I$，对第 $j$ 片考虑
$$
             (u,r)\longmapsto k_{v_{A_{u-iy,j}}}(r-iy)
                 \quad (u\in I,\ r\in\mathbb R).
$$
它在 $H^1(I_u;L^2(dr))$ 的范数至多 $C_{I,N}(1+j)^{-N}$。这是将输出的 $L^2$ 平移乘子 $e^{y s}$ 上界 $e^{y(j+2)}$ 与 (4) 的指数相消，用一次 $u$ 导数即可。每个固定片在这张图中趋于 $y=0$ 的实边，因输入在 Schwartz 图中连续且输出只含 $s\le j+2$。右侧求和后仍收敛。以 $L^2(dr;H^1(I_u))$ 的一维连续代表在 $u=r\in I$ 取迹，这是到 $L^2(I)$ 的有界映射。对实边的显式两支，一样可先作 $u$ 的一次导数再取迹，故得到 (5) 在 $A_r$ 上的实轴公式。所用紧区间换为连续的单位区间，常数至多按区间中心多项式增长，因而也给缓增分布收敛。

对每个 $\eta>0$，取
$$
        \frac{K(z)}{(z-i\eta)^l\sqrt{2(z-i\eta)}} .
$$
有相同类型的多项式上盖及实边，故实边 Fourier 支在非正轴。具体对支在 $s>0$ 的光滑紧窗作 Fourier 配对，移向下半面时至少得 $e^{-c y}$，足以送 $y\to\infty$。实轴上主支 $|\mathbf p|=|r|\sqrt{r^2+a^2}$，相位 $T$ 将动量多项式的径向系数换成 $r^l(r-ia)^l$。另一支 $|\mathbf p|=|r|\sqrt{r^2-a^2}$，而 $r-i\sqrt{2q}=r+\operatorname{sgn}(r)a$。故刚才的实边正是
$$
         \left(\frac r{r-i\eta}\right)^l
             \frac{\sqrt{2r}}{\sqrt{2(r-i\eta)}}\, k^-_{\ell,f}(r).
$$
两份预因子模至多一，且 (3) 的实边有统一范数界。送 $\eta\downarrow0$ 得到 (3)，无原点极点或遗漏的分布项。

## 高角的定量损失

由 (3) 及上下两半轴 Fourier 支撑，照 t16v 延迟稿的两份商，存在 $\omega_{\ell,f}$ 使
$$
 \begin{aligned}
 \int_{\mathbb R}
    \frac{\|U_\ell(r)f-\omega_{\ell,f}\|^2+
                    \|k^-_{\ell,f}(r)-\omega_{\ell,f}\|^2}{r^2} dr
     &=\int_{\mathbb R}\frac{\|k^-_{\ell,f}(r)-U_\ell(r)f\|^2}{r^2}dr\\
     &\le \frac{2}{l+1}
              \sum_{\sigma=\pm1}\|a^{-1/2} f_\sigma\|^2 .           \tag{6}
 \end{aligned}
$$
末行只用 $V$ 收缩及
$$
       \int_a^\infty\left(\frac{r-a}{r+a}\right)^l\frac{dr}{r^2}
              =\frac2a\int_0^1\frac{t^l}{(1+t)^2}dt .
$$
为证第一行，将 $(U_\ell f-k^-_{\ell,f})/r$ 分成两份半轴 Fourier 投影。乘回 $r$ 后的差项支在频率零，除以 $1+|r|$ 后二次可积，故是常数。由实边等距性和零端均方极限，$\|\omega_{\ell,f}\|=\|f\|$。任意 $z=x+iy$ 位于上半面，用 Poisson 核 $P_z(r)=y/(\pi|r-z|^2)$ 即得
$$
   0\le\|f\|^2-\|U_\ell(z) f\|^2
       \le\int P_z(r)\|U_\ell(r)f-\omega_{\ell,f}\|^2dr
       \le\frac{2|z|^2}{\pi y(l+1)}
                       \sum_\sigma\|a^{-1/2}f_\sigma\|^2.           \tag{7}
$$
同时 $\|U_\ell(z)f-\omega_{\ell,f}\|^2$ 也有同一上盖。因此对每枚稠密测试，$U_\ell(z)f$ 与 $U_\ell(w)f$ 的差趋零，范数趋于 $\|f\|$。由收缩性撤测试限制，即得 (1)。将 (1) 代入[通量 (2)](flux.md)给 (2)，正半轴上的复指数族由 Laplace 唯一性有稠密张成，$\sqrt a$ 的像也稠密。

式 (6) 使用两条实边的方向信息，并未宣称 $V$ 保范数。也没有把输出的角阶数送无穷与大物理参数的极限交换。
