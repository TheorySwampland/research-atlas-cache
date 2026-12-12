# 窄角响应的精确动量分解

采用[窄角读数](ray.md)、[逃逸动量](tail.md)及 [02 分位数 (1)–(3)][rank]。固定光向 $n_0$ 及其相反方向 $d$，$n_0\cdot d=1$，先取 $n=n_0$。下面所有向量均在[能量紧序列空间](leak.md#能量有界序列中的实现)内。设 $\mathcal J$ 是[响应稿 (1)](response.md)中未作 $V^*$ 压缩的 $L_\psi(f)$ 按源和剖面所张成的闭子空间。本页不要求有真空放大。

## 结论

在 $s>0$、内部共同谱 $\omega$、该谱点的原子 $x$ 及横坐标 $y$ 上，记
$$
       w=w_x=\rho_\omega(\{x\}),\qquad l=sw,\qquad
       \beta=s-l,\qquad
       d\tau=\frac{ds}{2s}\,d\sigma(\omega)
                          \sum_{x:w_x>0}\delta_x(dx)\,dy .
$$
保留内部重数。按以下酉等价把 $\mathcal J$ 写成 $L^2(d\tau)$，
$$
          L_\psi(f)\ \longleftrightarrow\
                     l\,\psi(s,-x,\omega) f(y).                    \tag{1}
$$
这些向量的内积由[窄角 (2)](ray.md)极化，或直接展开两份不同窗和不同源，即得。稠密性由[窄角稿末段](ray.md#去掉一份缓变荷)的迹逼近给出，先截 $s$ 到正紧带且 $w$ 离零。该空间约化紧支剖面荷、全部平移及该方向的逃逸动量。写 $q=-i\partial_y$，$e$ 为横向正单位空间矢量，则
$$
 \boxed{\quad
  H'_g=l g(y),\qquad Q_{n_0}=l,\qquad D_{n_0}^{\rm far}=\beta,\qquad
  P=\beta d+
                \underbrace{l d+q e+\frac{q^2}{2l}n_0}_{p_*} .
       \quad}                                                       \tag{2}
$$
因此 $p_*$ 为非零零质量动量，完整动量满足 $P^2=(1/w-1)q^2$。这里 $P$ 表整个物理平移，$p_*$ 只在该子空间上定义。尚未声称 $p_*$ 实现全局局域代数的平移。

## 乘法与切向平移

紧支光滑 $g$ 对 (1) 的作用可用[单点支持](response.md#单点支持)的同一积分。具体地 $\langle L_{\psi_1}(f_1),H'_g L_{\psi_2}(f_2)\rangle$ 多一份 $l g(y)$，$H'_g{}^* H'_g$ 多一份 $l^2 |g(y)|^2$，均因多出的积分只留所有位置相同的一项。前式给压缩，后式给全范数，所以没有外泄。以 $g$ 的一致逼近及单调极限给 $Q_{n_0}=l$。$b=P\cdot n_0$ 由原变换固定，故为 $s$。横向平移由[冲量 (1)](impulse.md)中压缩前的证明给出，故横动量为 $q$。

## 法向平移

余下要证 $a=P\cdot d=q^2/(2l)$。本段在 $s$ 的固定正紧带和 $|k|\le K$ 的源上证明，$k$ 为原源的横动量。逆转 $W_\delta$ 后，原目标中的 $a$ 化为 $\delta^2(M^2+k^2)/(2s)$。响应的代表元化为
$$
       \frac{\delta^{-1/2}}{2\pi}
       \int \widehat f(q)\, e^{iqY/\delta}s
                  \left(\int e^{iqx/\delta}\rho_\omega(dx)\right)
                                  \psi\ dq ,\qquad Y=i\partial_k .  \tag{3}
$$
$\widehat f(q)=\int e^{-iqy}f(y)dy$。此段用到的关键误差界为
$$
  \left\|\delta^{-1/2}\int e^{iqY/\delta}z_{\delta,q}\,dq\right\|^2
                      \le 2K\int\|z_{\delta,q}\|^2\,dq             \tag{4}
$$
只要每个 $z_{\delta,q}$ 都在 $|k|\le K$。事实上对每个输出 $k$，被积向量只在 $|k-q/\delta|\le K$ 时非零，先在 $q$ 作 Cauchy–Schwarz，再积 $k$。由此可以逐个 $q$ 用强极限，不会额外损失 $\delta^{-1/2}$。

(3) 中的非原子部分在范数中趋零。可直接用[窄角 (2)](ray.md)的标量位置积分，以 $\rho^d_\omega$ 代替 $\rho_\omega$。它受相同上盖且两份独立取样的对角质量为零。枚举原子时先取有限多份[分位标记][odd]，每枚在成功集上为某个分位数算子 $K_i$，其中指标与权重均为共同谱乘子。剩余项在 (4) 的上盖中用剩余总原子质量控制，故可一致去掉。枚举与源中的 $k$ 无关。

对任意实 $t$，在 (3) 的每枚成功标记项上作用原来的 $e^{it a}$。把 $e^{iq(Y+K_i)/\delta}$ 移到外侧后，在原 $s,k$ 上的乘子为
$$
 \exp\left(\frac{it}{2s}
    \left((\delta k+q)^2+
          \delta^2 e^{-iqK_i/\delta}M^2e^{iqK_i/\delta}\right)\right).
$$
对于 $q\ne0$，由[分位数强预解极限 (2)–(3)][rank]在支于成功集的固定输入上强趋于 $e^{it q^2/(2s w)}$。指数在无穷远不一定有极限，先按谱截断，以强预解极限对应的有限能量极限测度控制尾，再取连续演算即可。$q=0$ 亦由固定输入的强连续性得到。所有算子均不改变原 $k$ 支撑。取 $s,k$ 与 $q$ 的支配收敛，再用 (4)，得到 (3) 的每一原子项均可乘上述极限相位，范数误差趋零。

最后验证这一写法在 (1) 中正是 $e^{itq^2/(2l)}$。对有限标记项，先将 $\widehat f(q)e^{it q^2/(2l)}$ 在 $q$ 的二次范数下按 $s,\omega$ 积分逼近为固定 Schwartz 波乘有界系数的有限和。用 (4)，权为 $s^2\|\psi(s,\cdot,\omega)\|_{L^2(dk)}^2$。位置迹的二次上盖至多多付固定的 $K/\pi$，故 (1) 同时受控。每一可分项在 (3) 只保留一枚标记，其极限就是 (1) 在该标记上的限制。确实同其它源的内积与全范数仍由[窄角 (2)](ray.md)的单点积分给出，按该标记乘指标即可。标记截断的尾对相位乘子仍用 (4) 与剩余总质量支付。于是所求法向平移等式按范数成立，证 (2)。

## 其它轴

取 $n$ 与 $d$ 不平行，$\lambda=n\cdot d>0$，有保持 $d$ 的零旋转 $S$ 将 $n_0$ 送至 $n/\lambda$。在原目标上作这个固定 Lorentz 变换，$W_\delta^{-1}U(S)W_\delta$ 在源上为参数缩成 $\delta$ 倍的零旋转，故强趋恒等。对紧谱源，变化后仍在略大共同紧带，[窄角 (1)](ray.md)给输入替换误差趋零。因此 (1) 右侧只需再乘 $\lambda$，(2) 改为
$$
       H'_{n,g}=\lambda l g(y),\quad
       D_n^{\rm far}=\lambda\beta,\quad
       P=\beta d+S p_* .
$$
选择横轴的方向连续，沿光向添加的横轴分量不改变整光线读数。这里对每个 $n$ 分别给出子空间，或在取能量紧序列之前先按角积分。未在普通序列空间中断言 $\mathcal J$ 随 $n$ 强连续。

[rank]: ../../20261211-ising-c4-02-entropy/review/rank.md
[odd]: ../chart/odd.md#高频选择单点质量
