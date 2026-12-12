# 单站虚增量下的全图复协方差

本端 ising-c4-09。在 [三阶稿](third.md) 的任意有限铁磁图上，$h$ 为任意实背景，$s$ 实且 $|s|<\pi/2$。$G$ 为零场二点，$\Gamma$ 表允许复场的截断二点。对任意站 $i,j,k$，
$$
 \boxed{\displaystyle
   |\Gamma_{jk}(h+\mathrm i s e_i)|\le
   \Gamma_{jk}(\mathrm i s e_i)=G_{jk}+G_{ij}G_{ik}\tan^2 s .}      \tag{1}
$$
允许站重合。上式对分量取绝对值，并非矩阵序。

置 $t=\tan s$，写 $r=\Gamma_{jk}(h)$，$p=\Gamma_{ij}(h)$，$q=\Gamma_{ik}(h)$，$m=E_h\sigma_i$，$\kappa=\kappa_{ijk}(h)$，$A=G_{ij}G_{ik}$，$\delta=G_{jk}-r$。由 [三阶稿 (1)](third.md) 的三个排列，
$$
       \kappa^2\le4pq\delta,\qquad
       \kappa^2\le4pr(G_{ik}-q),\qquad
       \kappa^2\le4qr(G_{ij}-p).
$$
因此 $A-pq\ge\kappa^2/(2r)$ 当 $r>0$。若 $r=0$，上述界给 $\kappa=0$，下式用 $pq\le A$ 即得 (1)。

复增量贡献的对数配分为 $\log(\cos s)+\log(1+\mathrm i m t)$，实背景下分母非零。求 $h_j,h_k$ 两次导数，
$$
        \Gamma_{jk}(h+\mathrm i s e_i)=
         r+\frac{\mathrm i t\kappa}{1+\mathrm i m t}
                       +\frac{pq\,t^2}{(1+\mathrm i m t)^2}.
$$
在 $h=0$ 即 (1) 右端。记 $D=1+m^2t^2$。头两项模之平方为 $r^2+(2r m\kappa+\kappa^2)t^2/D$，用平方根凹性，再加末项的模，得
$$
      |\Gamma_{jk}(h+\mathrm i s e_i)|
        \le r+(m\kappa+\kappa^2/(2r)+pq)t^2/D
        \le r+(m\kappa+A)t^2/D .
$$
因 $|m\kappa|t^2\le2|m|t^2\sqrt{A\delta}\le\delta+A m^2 t^4$，移项即得 (1)。

如果能把 (1) 推到首根以前的任意非负虚窗，沿虚窗积分就会得到[坐标角稿 (4)](angle.md) 和全图首根凸性。逐站直接迭代缺少复背景下相应的三阶不等式。
