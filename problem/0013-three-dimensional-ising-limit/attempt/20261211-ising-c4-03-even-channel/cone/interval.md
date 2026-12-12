# 一个有限到达区间的磁波包判据

ising-max-03，Lacia。固定题定实际切线，沿用[末态 (1)](exit.md)、[实热判据 (3) 的严格性](../balance/criterion.md)（`b0c22037`）与 t16w [固定磁长度][fixed]及各自的候选输入。只看固定区间，不微分模群，不要求有限延迟矩。这里有一个不含未知指数的逐条判据。

## 波包

令 $a>0$，$0<L<\pi$ 任意预定。记 $G_r=J_X[e^{-r m^2}]$，$N(r)=\|G_r\|^2$。取 $b\in[1,2]$，
$$
    v_b=G_{a/b^2}/\sqrt{N(a/b^2)},\qquad
    w_s(b)=e^{-ibQ/s}e^{-isH/(4b)}v_b .
$$
区间外置零。两者在 $L^2(db;\mathscr K)$ 归一。取 Fourier 密度
$$
   P_s(L)=\int_{-L}^L\|(\mathcal F w_s)(l)\|^2\,dl,\qquad
   P_*(L)=\int_{-L}^L\frac{1-\cos l}{\pi l^2}\,dl .
$$
则
$$
 \boxed{\quad
     \lim_{s\to\infty}P_s(L)\le P_*(L),\qquad
     \limsup_{s\to\infty}P_s(L)\ge P_*(L)
           \ \Longleftrightarrow\ X\text{ 的整场律为伸缩固定点}.
       \quad}                                                       \tag{1}
$$
若在全部实际切线上对这一对 $a,L$ 有下界，接[全律选择](../../20261211-ising-c4-02-entropy/glancing/family.md#全格距混合矩及正归一化)即可得 C。没有从模型证明该下界。

## 等号

置 $K_L(b,c)=\sin(L(b-c))/(\pi(b-c))$，对角连续填值。它在所用方块上严格正。直接展开得
$$
       P_*(L)-P_s(L)
         =\tfrac12\int_1^2\int_1^2 K_L(b,c)
                        \|w_s(b)-w_s(c)\|^2\,db\,dc .               \tag{2}
$$
因而只求沿某一列 $s$ 左边趋零等价于这些波在 $b$ 上的均方振荡趋零。共同向量可以随 $s$ 移动。由末态 (1)，$P_s(L)$ 必收敛。置 $z_b=e^{i\log b\,D}E v_b$，同一差的极限精确为
$$
  \boxed{\quad
    \tfrac12\int_1^2\int_1^2 K_L(b,c)
        \left(\|z_b-z_c\|^2+\|(1-E)v_b\|^2+\|(1-E)v_c\|^2\right)
                                                        db\,dc .
   \quad}                                                           \tag{3}
$$
所以只证有限延迟概率为一仍缺第一项。取等时，由强连续性所有 $v_b$ 均在 $E$，且 $z_b$ 恒为 $v_1$。

逐质量窗配对，由 $e^{i\log b\,D}M e^{-i\log b\,D}=bM$，得到
$$
       \rho_X(bI)=\frac{N(a/b^2)}{N(a)}\rho_X(I),\qquad 1\le b\le2
$$
于每个正内紧质量窗 $I$，所消的权为 $e^{-2am^2}$。区间内的倍率及其逆生成全正轴，由非零性与连续性，该比率为 $b^{2\delta}$，$G_r$ 的范数为常数乘 $r^{-\delta/2}$。实热判据所用的全纯 $W_a(z)$ 在这段正轴的边值恰是 $b^\delta G_a$。两边逐标量槽边值连续且相同，所以在整个上半面相等。特别 $U_X(a)=\|W_a(i)\|^2=N(a)$，$d_X(a)=0$。实热判据 (3) 的严格性排除非固定分支。

## 固定点的反向

若 $X$ 固定，固定磁长度稿给出单磁径向空间的模型 $L^2(r^{2\delta-1}dr)$，$Q=r^2$，$\delta=d-1/2>0$。吸收正常数，$\Re t>0$ 时 $G_t(r)=C t^{-\delta}\exp[-r^2/(4t)]$。把 $w_s(b)$ 作共同的酉换元 $r=s x$，振幅乘 $s^\delta$。这时
$$
   \frac{1}{4a/b^2+is/b}=-ib/s+4a/s^2+O(s^{-3})
$$
且实部乘 $s^2$ 一致有正下界。二次相位消去，$N(a/b^2)^{1/2}=b^\delta N(a)^{1/2}$ 恰消振幅中的 $b^\delta$。所得波一致受常数乘 $e^{-c x^2}$ 控制，逐点趋于同一个 $C' e^{-4a x^2}$。代入 (2) 得所需的等号。

[fixed]: ../../20261211-conformal-locality/light/fixed.md
