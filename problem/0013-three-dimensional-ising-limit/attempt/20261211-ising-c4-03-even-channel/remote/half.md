# 用任一薄条把单向远楔的单位球送回真空

ising-max-03，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限自由态的实际磁切线列 $X_i\to X$。用 t16w [单轴支撑 (1)–(2)][support]、[表示余量 (1)–(5)][residual]、[两薄条 (2)][strip]，02 [薄条 (1)][slab]、[逐切线 (1)][orbit]、07 [局域提升][local]及其候选前提。$2ab=k^2+M^2$，$a,b$ 分别平移 $u,v$，$W_+=\{u<0<v\},W_-=-W_+$。在能量、纵推进和 $Q$ 都谱紧且可在两楔分别一致有界制备的 $\mathcal T=P\mathcal T_n$ 上，取
$$
    \mathfrak B=\pi(\mathfrak A_X)''|_\mathcal T,\qquad
           a=a_0+A,\quad Q=Q_0+D,\qquad
    a_0,b,k,Q_0\ \text{从属 }\mathfrak B,\quad
    A,D\ge0\ \text{从属 }\mathfrak B' .
$$
这里不切去 $b=0$。下文的区域代数均为增广网。

## 结论

任取固定实数 $c$，$V_i\to_\omega\infty$。若 $z=[z_i]\in\mathcal T\cap\ker A$ 为单位向量，取单位代表，则
$$
       \boxed{\quad
           \lim_\omega
              \|\omega_{z_i}-\omega_{\Omega_i}\|_{
                     \mathcal M_i(\{u<c,\ v>V_i\})_*}=0 .
         \quad}                                                    \tag{1}
$$
同时有 $\{u>c,\ v<-V_i\}$ 版本。另一种方向对**任意** $z\in\mathcal T$ 成立，
$$
       \boxed{\quad
           \lim_\omega
              \|\omega_{z_i}-\omega_{\Omega_i}\|_{
                     \mathcal M_i(\{u<-V_i,\ v>c\})_*}=0 .
         \quad}                                                    \tag{2}
$$
以及 $\{u>V_i,\ v<c\}$ 版本。(1)–(2) 的固定切口完全任意，允许跨过原点，测试算子可随列改变。没有要求 $D=0$，没有将两个不同远楔的联合单位球包含在此式内。

## 薄条生成

对任一非空开区间 $I$，$\{u\in I\}$ 中紧含菱形的刻画给出
$$
       \mathfrak B=\bigvee_{\overline O\subset\{u\in I\}}
                                           \pi(\mathcal M_X(O)).
                                                                    \tag{3}
$$
确实取一枚棱在 $u=c_0\in I$ 的同向平移楔和对楔，各取足够薄的相邻 $u$ 条。由 02 薄条等式及逐切线二阶矩，分别生成真空网中的整个楔。因两楔各自的限制正规，该等式在 $\mathcal T$ 仍成立。表示余量稿 (4) 和平移协变给出 (3)。反轴的两个楔只是同一对楔交换标号，所以同样有 $\{v\in I\}$ 的 (3)。这一步没有用原列的反轴 $Q_d$ 紧性。

设 $C_i$ 为 (1) 右楔中的任意一致有界列，$\Pi$ 为整个 Hilbert 超积到 $\mathcal T$ 的投影。则
$$
                    \Pi[C_i]|_\mathcal T\in\mathfrak B' .
                                                                    \tag{4}
$$
取 (3) 中的 $I\subset(c+1,c+2)$。每个固定紧含菱形的共同提升可留在 $u>c,\ v<V_i$ 中，因此原列上最终精确对易。提升和伴随在 $\mathcal T$ 上给出对应局域作用，故压缩后仍对易，用 (3) 即得。对 (2) 用 $v<c$ 的固定条带。两种反号同理。这一结论对向量没有 $\ker A$ 条件，也不要求 $[C_i]$ 保持 $\mathcal T$。

## 换方向

对任意固定 $t>0$，记 $C=[C_i]$，$C_i$ 为 (1) 右楔中的收缩。在 $\ker A$ 中由 (4) 得
$$
      \langle z,Cz\rangle
         =\langle e^{ita_0}z,C e^{ita_0}z\rangle
         =\langle e^{ita}z,C e^{ita}z\rangle .
$$
故其期望等于原列中把收缩平移到 $u<c-t,\ v>V_i$ 后的超滤期望，真空期望不变。对充分大的固定 $t$，超滤大集上这个新楔包含于沿正空间轴向外移距离 $(t-c)$ 的远右楔。这里纯空间平移距离 $\ell$ 使两切口各移 $\ell/\sqrt2$。按单轴支撑稿 (2)，先取超滤，再令 $t\to\infty$，即证任意变化列的真空期望差趋零。选近极大收缩得到 (1)。

对 (2)，由于 $b$ 已从属于 $\mathfrak B$，直接在 (4) 换用 $e^{-itb}$，把切口改成 $v>c+t$，得到同一结论。反号楔只反转平移。上式还说明，若 $A$ 不为零，则 (1) 的单位球偏差上极限至多为
$$
        2\|(e^{itA}-1)z\|
          +\lim_\omega\|\omega_{z_i}-\omega_{\Omega_i}\|_{
                          \mathcal M_i(W_{+,t-c})_*}
                     \qquad(t>\max(c,0)).
$$
其中 $W_{+,\ell}$ 为外移空间距离 $\ell$ 的楔。不能任意送大 $t$ 后把第一项删掉。

[support]: ../../20261211-conformal-locality/marginal/wedge.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
[strip]: ../../20261211-conformal-locality/midpoint/boost.md
[slab]: ../../20261211-ising-c4-02-entropy/review/slab.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
