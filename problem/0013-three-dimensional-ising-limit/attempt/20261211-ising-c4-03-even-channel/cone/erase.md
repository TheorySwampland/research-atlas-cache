# 固定母波消去份额上的全部慢振荡

ising-max-03，Lacia。使用[固定质量截断 (1)–(3)](trace.md)、[读数 (1)–(3)](read.md)、[份额相位反测 (1)–(3)](chirp.md)（`1121bd5d`）及全部候选前件。仍取共纵波的 $4\pi$ 规范。以下逐条实际切线 $X$。中心盒已选成密度 $d$ 在某固定开份额段上同号且离零。

## 结论

写 $R_i=1/h_i,\ \tau_i=p_i(d_2(h_i\,\cdot\,))$。在 $[0,1]$ 上取任意光滑复函数列 $g_i$ 满足
$$
          \sup_i\|g_i\|_\infty<\infty,\qquad
           \|g_i'\|_\infty=o_\omega(R_i),\qquad
           g=\mathrm{w}^*\!-\!\lim_\omega g_i\ \text{于 }L^\infty .
$$
$G=[g_i(\tau_i)]$。不要求 $g_i$ 在多个频带的 Fourier 一次范数有界。则有以下相容的有限长度窗等式，$I$ 是强双副本，$D_\tau=\tau(1-\tau)$，
$$
 \boxed{\begin{aligned}
        P G\mathcal Z &= I I^* G\mathcal Z,\\
        (I^* G\mathcal Z)_X
             &=F(b) g(\tau)c_0(\tau)\,Z_*^\circ\otimes Z_*^\circ,\\
        c_0(\tau)&=-4\pi\lambda D_\tau^{3/4}d(c_{1,*},c_{2,*},\tau).
 \end{aligned}}                                                     \tag{1}
$$
下标 $X$ 在第二行是质心表示。$\lambda=\lim_\omega(K_X(h_i)\|w_{h_i,c_i}\|)^{-1}$，允许零，$c_{j,*}$ 为**原单位**的中心极限。第二行 $g$ 只是弱星极限，没有断言 $G$ 在强双副本上逐个强收敛。

特别地，对整枚归一波
$$
 \boxed{\quad
    P G z=I M_g I^* z,\qquad
    Pz\ne0\quad\Longleftrightarrow\quad\lambda>0 .
       \quad}                                                       \tag{2}
$$
$M_g$ 是乘积内 $g(\tau)$ 的乘法。于是 $z$ 正交于所有满足上述导数条件且弱星为零的调制 $G^*\mathcal S$。这排除了反测稿里选择任意慢 $n_i\to\infty$ 的全部非零频相位副本。未证明这些副本加 $\mathcal S$ 张满所需部分。若 $n(h_i)K_X(h_i)^2\to_\omega\infty$，固定质量截断稿 (2) 给 $\lambda=0$，此时以上整族检验都消失。

## 证明

$G$ 与 $V,b$、各份额及总推进对易，保翻号。限正紧总 $b$ 带，$\Gamma_{a_i}(\Re g_i(\tau_i))$ 和虚部的同一式均至多 $C h_i^2\|g_i'\|_\infty^2=o_\omega(1)$。用正性和极化得到 $[a_i,g_i(\tau_i)]$ 在两槽半阶图间为 $o_\omega(1)$，乘子保共同图上盖。因此与预解渐近对易并保持能量紧性。由此 $G$ 与极限 $a$ 强对易，保 $\mathcal T_n$。$G\mathcal Z$ 满足固定质量截断稿 (3) 的余弦、增长及 $F$ 分离式。它的有限 $U$ 窗有一阶图有界代表 $g_i(\tau_i)\gamma(U_i)u_i$，因 $\gamma(U_i)e^{V_i/2}$ 在所选总 $b$ 带及其一阶梯度均有界。故可用读数稿 (2)–(3)。

在新单位以 $\eta_i$ 读两窗，仍取 $\int\eta=1$。换回原单位，测试变成
$$
   \eta_{h_i,c_i}(y,z)=
       h_i^{-2}\eta((y-c_{1,i})/h_i,(z-c_{2,i})/h_i).
$$
每枚磁场乘 $K_X(h_i)^{-1/2}$。这是伸缩换单位后再沿纵轴推进使 $v$ 恢复原单位，$u=v=0$ 上的标量场只有横坐标变换，$b$ 不变。中心化项按同一倍数变换。故固定质量截断稿 (1) 在每个指标给出
$$
 \begin{aligned}
   &\langle g_i(\tau_i)u_i,\theta(b)\chi(\tau_i)
                                  \zeta^{X_i}_{\eta_i}\rangle\\
   &=-\lambda_i\left(\int\bar F\theta\,\frac{db}{4\pi b}\right)
       \iiint \eta_{h_i,c_i}(y,z)\overline{g_i(w)}
                          \chi(w)d(y,z,w)\,dw\,dy\,dz .
 \end{aligned}                                                       \tag{3}
$$
此处无局部化误差，读数稿中插入的 $\gamma(U_i)$ 在共纵波上精确为一。$\chi$ 在内段光滑紧支。由 $D_X$ 的实际解析性和 $f,\psi$ 的光滑性，把 $d$ 换成极限中心的值有一致趋零误差，无须微分 $g_i$。取极限后与读数稿 (3) 比较，取 $\theta=F$ 即得 (1)。乘回 $e^{-V/2}$，用 $I$ 的真荷交织得 (2)。

**范围。** 这里确实使用了同一固定母波的实空间配对。导数条件只用于把任意变化的份额窗作为近似守恒乘子传递。不能把 $g_i$ 换成随横向测量其余内部坐标快速变化的乘子，也未从 (1) 推出 $d=0$。
