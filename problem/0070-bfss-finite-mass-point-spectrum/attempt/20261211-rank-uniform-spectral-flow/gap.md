# 跨秩的定量近零排除

本节的目标是从[量化波长逃逸](escape.md) 得到一个对所有秩用同一函数表示的正点谱下界。它比原题所需的 $1/N$ 尺度小得多。常数尚未数值化。

## 结论

记 $\mathfrak c_N=V_B+V_F/2$，作为[自旋形式](spin.md#产品上追踪每块的作用) 延拓到 $D(h_N)$。有绝对常数 $A>1$ 使得，对 $0<\eta\le1/4$、$N\ge2$，令
\[
  b_N(\eta)=(A N/\eta)^{-A^{N^2}} .
\]
则
\[
 \boxed{\quad
 \left\|\mathbf1_{\{|h_N-q^2|\le \delta q^2\}}\mathfrak c_N
              \mathbf1_{\{|h_N-q^2|\le\delta q^2\}}\right\|
  \le \eta q^2,\qquad 0<q,\delta\le b_N(\eta).
 \quad} \tag{1}
\]
特别地，对另一绝对常数 $C$，
\[
 \boxed{\quad
 \sigma_{\rm p}(h_N)\cap(0,\exp(-\exp(C N^2))]=\varnothing .
 \quad} \tag{2}
\]
这里是纸面证明，尤其需要继续复核[内禀多块切片](tube.md) 及[有序切片](slice.md) 的域和常数。证明使用原题超荷代数、这两种局部坐标和本次估计。无需预先接受 Qi 的固定秩 Mourre 估计、OpenAI 的轮廓完备性或任意零模唯一性。只取 $\eta=1/4$ 便足够推出 (2)。

## 将标量窄窗变为一列

令 $\Pi$ 为 (1) 的窗，$u\in\operatorname{Ran}\Pi$ 是单位列。$\Gamma_\alpha=Q_\alpha h_N^{-1/2}$ 在窗上给出 Clifford 表示。用 $2^{16}$ 个单项式作输入正交基，$\gamma'_\alpha$ 表示左乘抽象 Clifford 生成元的矩阵，$U e_I=\Gamma_I u$。用归一化的列迹，
\[
 \|U\|_\tau=1,\qquad \max_\alpha\|Q_\alpha U-q U\gamma'_\alpha\|_\tau
              \le 2\delta q .
\]
这里不要求各列正交。为追踪 $\mathfrak c$，用
\[
 \Pi\mathfrak c_N\Pi=\tfrac12\{Q_\alpha|_{\operatorname{Ran}\Pi},
                         \Pi\mathfrak m_\alpha\Pi\}
\]
作为窗上算符。右边将 $Q_\alpha$ 换成 $q\Gamma_\alpha$ 的误差至多 $C N^2 q^2\delta$，由[自旋界 (1)](spin.md#直接恒等式) 即得。所得反对易子与 $\Gamma_\alpha$ 对易。逐个生成元使用这一观察，得
\[
 |\mathfrak c_N[U]-\mathfrak c_N[u]|\le C N^2 q^2\delta .
\]
用[自旋式 (4)](spin.md#产品上追踪每块的作用)，取固定相对宽度 $1/4$ 得
\[
 \mathcal S(U)=10-\frac6{q^2}\mathfrak c_N[u]+O(N^2\delta). \tag{3}
\]
以下保留同一输入 Clifford 系。

## 一步归纳

秩一无内部块，结论平凡。令 $0<\gamma<1/4$ 使小于 $N$ 的每个秩在 $0<q',\delta'\le\gamma$ 上均已知 (1) 的右端为 $(\eta/4)(q')^2$。取 $D=\lambda q^2$，$0<\lambda<\gamma/4$。对**任一真分拆产品**的 $|h_s-q^2|\le D$ 窗，若 $q\le\gamma$，则
\[
 \left|\sum_j\mathfrak c_{n_j}[v_0]\right|
 \le q^2\left(\tfrac{\eta}{4}(1+(N+1)\lambda)
                       +C N^2\lambda/\gamma\right)\|v_0\|_\tau^2. \tag{4}
\]
逐块按旁观能量纤维化。中心 $x=q^2-e_{\rm rest}\ge D/\gamma$ 时相对宽度至多 $\gamma$，且 $\sqrt x\le q$，使用归纳假设。否则粗估为 $C n_j^2 D/\gamma$。在联合谱上各正中心之和至多 $q^2+(N+1)D$，且 $\sum n_j^2\le N^2$，证明 (4)。该估计对任意真分拆产品的直和同样成立。

取 $H$ 很大，$H\ge C N^8$，并取二进数 $H/(8q)\le L< H/(4q)$。对 $U$ 只用一次[改进切片 (1)](scale.md#结果)，取 $a=3/2$，选长度至少 $r/4$ 的轴。外项真分裂，因在 $r\asymp R$ 上无迹条件给出相邻隙至少 $r/(2N^{3/2})$，大于开关上端 $2g$。设
\[
 q,\delta\le (2H)^{-C_4^N}
\]
使[波长逃逸 (1)](escape.md) 可用。取 $C_4$ 足够大，并令 $H$ 也大于固定的绝对常数，保证切片所需的小量条件（包括固定小秩时）。内项的范数至多 $H^{-1}$。只留下真分拆的列 $v$，得
\[
 \begin{aligned}
 &\max_\alpha\|Q^s_\alpha v-qv\gamma'_\alpha\|_\tau
      \le C q(\delta+N^7/H),\\
 & |1-\|v\|_\tau^2|+
        |\mathcal S(v)-\mathcal S(U)|
      \le C N^2(\delta+N^7/H). \tag{5}
 \end{aligned}
\]
内项的自旋贡献单独用 $C N^2 H^{-2}$ 界住。这里不需要将截断后内项的能量乘子当成有界算符。

投影 $v_0=\mathbf1_{\{|h_s-q^2|\le D\}}v$。再用[自旋式 (4)](spin.md#产品上追踪每块的作用) 并比较 (3)、(5)，得
\[
 \frac{|\mathfrak c_N[u]|}{q^2}
 \le \frac{\eta}{4}(1+(N+1)\lambda)+
     C N^2\frac{\lambda}{\gamma}
     +C N^2\frac{\delta+N^7/H}{\lambda}.
\]
取 $\lambda=c\eta\gamma/N^2$、$H=C N^{10}/(\lambda\eta)$，先取 $c$ 小，再取 $C$ 大。若 $q,\delta\le(2H)^{-C_4^N}$，则 $q\le\gamma$ 且右边至多 $\eta$。

关于 (5) 的小秩适用性，[改进切片](scale.md) 写为充分大秩的形式。证明中需吸收的项为 $Cq N^{3a/2}L^{-1/2}$，以及各局部超荷、梯度界使用的 $L\ge N^{4a+2}/q$。将右边再乘充分大的绝对常数，就同时适用于所有 $N\ge2$。上面的 $H$ 选择保证了这两条。

## 解出递推

令 $b_1^*=1/8$。给定秩 $n$ 和误差 $\eta$，取
\[
 \gamma=\min(1/8,\min_{m<n} b_m^*(\eta/4)),\qquad
 b_n^*(\eta)=(C n^{12}/(\gamma\eta^2))^{-C_4^n} .
\]
常数按上一步取大，这就是足够的参数范围。沿任意严格降秩链至多经过 $N$ 次，每个误差参数的倒数至多 $4^N/\eta$。对倒数取对数，每层最多乘一次 $C_4^n$ 并在乘前加 $C\log(C N 4^N/\eta)$。因此
\[
 \log(1/b_N^*(\eta))
 \le C (N+1) C_4^{N(N+1)/2}\log(C N 4^N/\eta)
 \le A^{N^2}\log(A N/\eta).
\]
这就得到 (1)。实际正原子满足 $\mathfrak c_N=q^2/3$，由[弱维里式](shear.md#本征空间上的弱维里式) 直接得出。因此 (1) 与 $\eta=1/4$ 给 (2)，包括嵌入原子。

## 尺度缺口

(1) 同步控制起始能量和相对宽度，(2) 没有给出 $N e_N$ 的正下界。对 (2) 做反解，只能说明能量 $E$ 趋零的原子要求 $N\gtrsim\sqrt{\log\log(1/E)}$。要抵达原题，还需消去对极低能起点的依赖，或者找到不能与质量窗内的精确原子并存的附加条件。
