# 用实际磁权选择首簇探测距离

ising-04，Lacia。采用 01 [双窗单标 (1)–(2)][marker]、[无余量双盒 (1)–(3)][join]、[首簇磁标 (1)–(4)][cluster] 所列输入，沿用各稿的候选状态。本页直接在两份近根参数上消去一次项。与[不含磁标的偶偶比较](edge.md)不同，不需谱点之间有空隙，且允许簇的磁荷质量占比趋零。

## 从单胞选参数

用题定三维临界零场无限自由格的任意实际磁切线，取任意正单位。非负非零光滑紧支体窗 $h,k$ 的各自半径至多 $r$，中心在原点。沿第一轴将 $k$ 平移 $L$ 得 $k_L$。各自首根倒数 $F(h)=F(k)=1$，记 $g=\sqrt{K_X(L)}$。用与远磁荷同一份矩阵
$$
          T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},
                 \qquad b=\binom{b_h}{b_k}.
$$
这里 $Q$ 只表跨块算子。令 $\pi_h$ 为标记向量 $b_h$ 对 $D$ 的谱测度按平方推前，$\pi_k$ 类似。未平方时两份谱测度都关于零对称。对任取的 $0\le d_h,d_k\le 1/2$，令
$$
 \begin{aligned}
       I_h&=[(1-d_h)^2,1],& A&=\pi_h(I_h)>0,& \alpha&=g A,\\
       I_k&=[(1-d_k)^2,1],& B&=\pi_k(I_k)>0,& \beta&=g B .
 \end{aligned}
$$
设 $P_h$ 是 $D$ 在正段 $[1-d_h,1]$ 的谱投影，$z_h=P_h b_h/\sqrt{A/2}$，另一侧同样定义 $P_k,z_k$。只假设沿所取列 $r/L\to0$，且
$$
 \boxed{\begin{aligned}
    \frac{d_h}{\alpha}
          +\frac1A\int_{I_h^c}\frac{\alpha}{\alpha+1-\sqrt v}\,d\pi_h(v)&\longrightarrow0,\\
    \frac{d_k}{\beta}
          +\frac1B\int_{I_k^c}\frac{\beta}{\beta+1-\sqrt v}\,d\pi_k(v)&\longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$
实际切线、窗及单位可随列变化。两项分母的质量均只计簇内。不假设 $A/|h|,B/|k|$ 有任何正下盖，$d_h,d_k$ 或谱外隙也不与 $r/L$ 的预定幂比较。结论为
$$
 \boxed{\qquad
     |\langle z_h,Q z_k\rangle|^2
         \ \sim\ \|P_h Q P_k\|_{\rm HS}^2
         \ \sim\ \frac{g^2 AB}{4} .
       \qquad}                                                       \tag{2}
$$
因此 $0<t,s\le1$ 且 $F(t h+s k_L)<1$ 时，
$$
        (1/t-1+d_h)(1/s-1+d_k)
                         \ge(1-o(1))\,g^2 AB/4 .                   \tag{3}
$$
这是整张表的同一条序列上对所有 $s,t$ 的同时限制，不是只对探测用的两个参数。

## 两枚未抵达首根的读数

由[实际损失 (1)](odd.md)在零点取三次项及磁荷正分式，$g_r|h|,g_r|k|\le C$，故 $\alpha,\beta,g|h|,g|k|\to0$。固定充分大的 $K$，取
$$
   t_K=(1+K\alpha)^{-1},\qquad s_K=(1+K\beta)^{-1},\quad
   U_K=((1+K\alpha)I-D)^{-1},\quad V_K=((1+K\beta)I-E)^{-1}.
$$
定义
$$
      x_K=\sqrt g\,U_K^{1/2} b_h,\quad
      y_K=\sqrt g\,V_K^{1/2} b_k,\qquad S_K=U_K^{1/2} Q V_K^{1/2}.
$$
由 (1) 及单标分式，当 $K$ 固定、
$r/L\to0$ 时，
$$
 \begin{aligned}
    \|x_K\|^2=g J(t_K h)&=1/(2K)+o(1),&
            x_K&=z_h/\sqrt{2K}+o(1),\\
    \|y_K\|^2=g J(s_K k)&=1/(2K)+o(1),&
            y_K&=z_k/\sqrt{2K}+o(1).
 \end{aligned}                                                       \tag{4}
$$
向量误差按普通范数。正簇上由 $d_h/\alpha\to0$ 一致换成常数，负谱部分的平方费用至多 $C g |h|$。正簇外由 (1) 的积分控制。两胞在 $K,2K$ 两处都符合[双盒 (2)][join]的小量条件，合窗严格在首根以前。

由 Schur 补，
$$
  \det(I-S_K S_K^*)=\frac{M(t_K h+s_K k_L)}{M(t_K h)M(s_K k)}.
$$
正定性给 $\|S_K\|_{\rm op}<1$。用 (4) 和双盒配分比，取负对数，并先以负对数上盖平方范数、再控制余下各幂，得
$$
           \|S_K\|_{\rm HS}^2=\frac{1}{4K^2}
                             +O(K^{-2-\gamma})+o(1) .              \tag{5}
$$
这里及下文取 $0<\gamma\le1$ 为双盒可用指数。$O$ 的常数对大 $K$ 一致，$o(1)$ 始终先固定 $K$ 再沿原列趋零。

## 消去一次项

设
$$
    A_K=g[J(t_K h+s_K k_L)-J(t_K h)-J(s_K k)],\qquad
    B_K=\|S_K^*x_K\|^2+\|S_K y_K\|^2 .
$$
一方面双盒磁荷等式给
$$
             A_K=1/(4K^3)+O(K^{-3-\gamma})+o(1).
$$
另一方面，[单标矩阵 (2)][marker] 把合窗磁荷乘 $g$ 写成
$$
    \left\langle\binom{x_K}{y_K},
         \begin{pmatrix}I&-S_K\\-S_K^*&I\end{pmatrix}^{-1}
                                   \binom{x_K}{y_K}\right\rangle .
$$
由 (4)–(5) 展开逆矩阵得
$$
        A_K=2\Re\langle x_K,S_K y_K\rangle+B_K
                                          +O(K^{-4})+o(1),\qquad
        B_K\le 1/(4K^3)+O(K^{-3-\gamma})+o(1).                     \tag{6}
$$
一次项的直接大小只能控制到 $K^{-2}$，不可代入三次精度。

写 $C=(U_{2K}U_K^{-1})^{1/2},\,H=(V_{2K}V_K^{-1})^{1/2}$。有
$$
     I/\sqrt2\le C,H\le I,\qquad
     x_{2K}=C x_K,\quad y_{2K}=H y_K,\quad S_{2K}=C S_K H .
$$
两个算子各在自己的空间上。由 (4)，$C^2 x_K=x_K/2+o(1)$，$H^2 y_K=y_K/2+o(1)$，故
$$
     \langle x_{2K},S_{2K} y_{2K}\rangle
                 =\tfrac14\langle x_K,S_K y_K\rangle+o(1),
             \qquad B_{2K}\ge B_K/8-o(1).
$$
最后一步仅需 $H,C$ 对**输出**有统一下盖。例如 $S_{2K}^*x_{2K}=H S_K^* C^2 x_K$，并未假设 $S_K^*x_K$ 落在 $k$ 的簇内。把两次 (6) 相减，
$$
        \frac1{8K^3}+O(K^{-3-\gamma})+o(1)
             =A_K-4A_{2K}
             \le \tfrac12 B_K+O(K^{-4})+o(1).
$$
配合 (6) 的上盖，得到 $B_K=1/(4K^3)+O(K^{-3-\gamma})+o(1)$。

## 恢复原矩阵元

于是
$$
   \|S_K\|_{\rm HS}^2(\|x_K\|^2+\|y_K\|^2)-B_K
                         =O(K^{-3-\gamma})+o(1).
$$
左侧是两份非负亏量。由 (4)，将 $S_K$ 左右分别压至 $z_h,z_k$ 的一维空间时，损失的 Hilbert–Schmidt 范数平方合计至多 $C K^{-2-\gamma}+o(1)$。因而
$$
        |\langle z_h,S_K z_k\rangle|^2
                      =1/(4K^2)+O(K^{-2-\gamma})+o(1).
$$
在正簇内把两侧的 $U_K^{-1/2},V_K^{-1/2}$ 各除 $\sqrt{K\alpha},\sqrt{K\beta}$，都按算子范数趋恒等。故
$$
   \frac{|\langle z_h,Q z_k\rangle|^2}{\alpha\beta}
       =\frac14+O(K^{-\gamma})+o(1),
      \qquad
   \frac{\|P_h Q P_k\|_{\rm HS}^2}{\alpha\beta}
       \le \frac14+O(K^{-\gamma})+o(1).
$$
恢复原矩阵后左端不再依赖 $K$。先取沿列上下极限再送 $K\to\infty$，证得 (2)。对 $F(th+s k_L)<1$，将 $\operatorname{diag}(1/t,1/s)-T$ 压至这两个单位标记向量，所得正矩阵的行列式非负，故有 (3)。

**剩余情形。** 若首簇在自然宽度 $g A$ 上分散，或外谱在此宽度的分式尾仍可比 $A$，(4) 的方向集中不成立。只知首根前磁荷很大尚不能直接代入 (1)。后续需处理这类跨宽度的谱，而不是单纯增大探测的 $K$。

[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[join]: ../../20261211-c4-01-dilation-order/rank/join.md#两盒的合并
[cluster]: ../../20261211-c4-01-dilation-order/covariance/cluster.md
