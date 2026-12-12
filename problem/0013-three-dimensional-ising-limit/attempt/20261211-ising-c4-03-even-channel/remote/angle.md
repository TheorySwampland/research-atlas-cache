# 外腿的非真空部分只配高于匹配尺度的反向角频

ising-max-03，Lacia。采用[整圈 (1)](annulus.md)、[两腿交织 (1)–(2)](column.md)、[外腿零动量 (1)](zero.md)、t16w [宏观零旋转 (2)–(3)][tilt]（`84de1b03`）的题定实际切线列与候选输入。只在最后使用[离散角律 (1)](../shell/law.md)之前的动量微分式。取 $z=[z_i]\in\mathcal E$ 为单位波，宏观坐标按 $R_i\to_\omega\infty$ 换元，第二腿真空投影记作 $p_i$。记 $N_i$ 为原单位反向零旋转生成元，取转向使
$$
          W_i(t)=e^{itN_i/R_i}
        :\ (a,b',k')\mapsto (a,b'+t k'+t^2 a/2,k'+ta)
$$
在状态上如此作用。$a$ 与宏观单位相同，$b'=R_i^2 b,\ k'=R_i k$。令 $L_i=(N_i\otimes1+1\otimes N_i)/R_i$，这里 $L_i$ 是算子，不是外圈半径。

## 先用角相位的整段

有
$$
   \boxed{\quad
       \|\mathbf1_{|L_i|\le C}(1\otimes(1-p_i))\zeta_i\|
                                  \longrightarrow_\omega0
                                  \qquad(C<\infty).
       \quad}                                                       \tag{1}
$$
特别地，若 $N_i/R_i$ 在原波上谱尾紧，则 $\operatorname{Tr}((1-p_i)\sigma_i)\to_\omega0$。因此 $z_i$ 在该宏观面上能由只读半径 $l_i\downarrow_\omega0$ 内圈记录的向量逼近。更一般地
$$
   \boxed{\quad
     \liminf_{i\to\omega}\operatorname{Tr}(p_i\sigma_i)
             \ge\liminf_{i\to\omega}
                         \|\mathbf1_{|N_i|\le C R_i}z_i\|^2
                            \qquad(C<\infty).
     \quad}                                                         \tag{2}
$$
这里 $C$ 的选择任意，无须假设端点无原子。若 $R_i$ 先选为相对于原波的充分慢发散列，且原波物理弱零，则 (2) 允许两边均零。

证明。令 $\eta_i=(1\otimes(1-p_i))\zeta_i$。由 t16w 的 (3) 和前向谱，$k'/a$ 在第二腿的这部分趋零。因为原项中非真空 $a>0$，不需要在极限上除零。可取 $h_i\to_\omega0$ 使投到 $|k'/a|\le h_i$ 损失 $o(1)$ 范数。该投影上的波经 $W_i(t)$ 后在 $|t|>2h_i$ 时与原投影正交。因此
$$
       |\langle\eta_i,(W_i(t)\otimes W_i(t))\eta_i\rangle|
                       \le o_\omega(1)+C'\mathbf1_{\{|t|\le2h_i\}} .
$$
取光滑紧支谱乘子，按 Fourier 的一次积分就得 (1)，不需要对超滤逐点极限用支配收敛。由[分腿交织 (2)](column.md)，$C_iW_i(t)z_i-(W_i(t)\otimes W_i(t))\zeta_i$ 在任意有界参数段上一致趋零，因其证明允许取任意有界参数列。故对 $0\le f\le1$ 光滑紧支且在 $[-C,C]$ 为一，
$$
    \langle z_i,f(N_i/R_i)z_i\rangle
              =\langle\zeta_i,f(L_i)\zeta_i\rangle+o_\omega(1)
              \le\operatorname{Tr}(p_i\sigma_i)+o_\omega(1).
$$
其中 $C_i^* C_i z_i-z_i\to0$ 来自分腿列的收缩性。得 (2)。若迹趋一，则 $F_i(u,y)$ 在乘积律下距只读 $u$ 的行平均为 $o(1)$，无条件密度比趋一可换回原律。

## 固定外波与角速率

设 $z_i=\varphi\otimes w_i$，$\varphi$ 固定外单位波。记 $J_i=M_i S_i$。则
$$
       \lim_\omega\operatorname{Tr}(p_i\sigma_i)
        \ \ge\ \lim_{K\to\infty}\lim_\omega
                             \|\mathbf1_{|J_i|\le K R_i}w_i\|^2 .
                                                                    \tag{3}
$$
先截 $M_i$ 于固定大带，外波取光滑紧支且 $b$ 离零。对 $|J_i|\le K R_i$，用
$N_i=i(k\partial_b+a\partial_k)+J_i/b$，得 $N_i/R_i$ 作用在该部分的范数有界。$J_i$ 与 $N_i$ 强对易，故 (2) 先取大 $C$ 再撤各截断即得 (3)。这没有使用变化外波的导数。

## 变尺度强紧的一个二择

设 $z_i$ 在原物理强副本上弱零且物理能量谱尾紧。有某条发散界 $D_i\to_\omega\infty$，使对每条 $1\ll R_i\le D_i$，由上述构造给出的 $\operatorname{Tr}(p_i\sigma_i)$ 均趋零。确实对每个固定正整数 $m$，所有 $1\le R\le m$ 时，换元后单位盘在原单位落入共同有界菱形。该盘的面乘法真空像的二次闭包在固定物理热时间后为强预紧族。这里用 07 [局域真空腿紧性][compact]于自伴的实、虚乘法，二者各自的真空腿范数不超过原范数；支撑放进共同较大原菱形后仍是其中的自伴元，先截断乘法再取二次闭包。因 $z_i$ 能量谱紧，令热时间趋零即得所有这类单位腿与 $z_i$ 的配对一致趋零。取对角列 $D_i$。宏观内圈 $l_i<1$，所以行平均部分范数趋零，得所述结论。

由此，若真有微观额外弱零波，则所有充分慢的倍率上外腿均有全量非真空质量；对任何使 $N_i/R_i$ 谱紧的快倍率，外腿都趋真空。与[秩下界 (3)–(4)](rank.md)合用，前一种情况下每个固定数目的 Schmidt 项都只占趋零质量。两种倍率上的面并非同一张，不能据此直接认同两份外腿。

[tilt]: ../../20261211-conformal-locality/marginal/tilt.md
[compact]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
