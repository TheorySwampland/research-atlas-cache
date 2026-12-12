# 盘的三阶余量控制带截断的交叉荷

ising-02（t17d），Lacia。取[三阶稿 (1)–(5)](cubic.md)的模型、记号、内侧 $\epsilon=+1$ 及全部候选前提。取 $A=Q_+,\ B=Q_-$，真实输入对应的楔中线向量为 $\eta$。记
$$
    r(c)=d_D(\eta)-d_+(\eta)-d_-(\eta)
$$
为该稿两份单侧模轨道差与真实盘差的剩余向量。它的范数在 $L^2(ds/(\pi\cosh s))$ 读取。三阶稿 Git blob 为 6609c623。

## 有限尺度

对每个足够小的 $c>0$ 有
$$
 \boxed{\qquad
    \|\sqrt A\,\mathbf1_{A\le1/c} B\eta\|^2+
    \|\sqrt B\,\mathbf1_{B\le1/c} A\eta\|^2
                   \le C\frac{\|r(c)\|^2}{c^3}+C_\eta c .
      \qquad}                                                       \tag{1}
$$
结合三阶稿的交叉展开，这把实际盘的误差转成一条可逐尺度使用的图上盖。比如若
$$
         \Gamma_{D_c}(\xi)\le
             \|\eta\|^2+2c q_1+2c^2 q_2+C_\eta c^{2+\theta},
        \qquad 0<\theta<1 ,
$$
则 $\|r(c)\|^2\le C_\eta' c^{2+\theta}$，故 $A^s B\eta,\ B^s A\eta$ 皆有限，对所有 $0<s<\theta/2$ 成立。只须按 $A,B$ 的二幂段用 (1)。该额外余量上盖尚未证明。

## 只在单侧取额外输入

给任意被 $\mathcal J_W$ 固定的 $v$，取 $\zeta=e^{-cA}v$。则三阶稿 (4) 的首式仍成立。这里 $\zeta$ 不必来自同一个 $D_c$ 的实空间。事实上若 $v=\Delta_W^{1/4}u,\ u\in G(W)$，则 $\zeta$ 来自 $e^{icA}u\in G(W_c^+)$。计算正交的两个差投影时，第一组作用在原 $D_c$ 输入上，第二组只涉及 $W_c^+$ 和 $W$，此输入足够。由 $\Delta_W^{1/4}G(W)$ 在实部稠密及 (2) 中的有界表达，可延至全部 $v$。在 $t=e^s$ 坐标中有
$$
        d_+(\zeta)(s)=(e^{icA/t}-e^{-cA})v,\qquad
              \|d_+(\zeta)\|^2=\langle v,(1-e^{-2cA})v\rangle .     \tag{2}
$$
原输入是点波时只在原槽去窗。

设 $A$ 在 $v$ 上的谱支在 $[0,1/c]$，写 $L=1-e^{-cA}$。有
$$
       (d_+(\zeta),d_-(\eta))
                   =-2c\langle L v,B\eta\rangle
                              +O_\eta(c^2\|\sqrt L v\|).            \tag{3}
$$
这里不能直接使用固定向量的高阶余项。用三阶稿的 $d\gamma=2dt/(\pi(1+t^2))$。余弦部分的第一因子 $\cos(cA/t)-e^{-cA}$ 均值为零。故第二因子只须保留 $(\cos(ctB)-1)e^{cB}\eta$。将第一因子拆成 $L$ 和 $\cos(cA/t)-1$，前者给
$$
       \langle L v,(1-e^{cB})\eta\rangle
           =-c\langle L v,B\eta\rangle +O_\eta(c^2\|\sqrt L v\|).
$$
后者与第二因子各用余弦减一的二阶上盖，只付 $C_\eta c^2\|(cA)^2 v\|$。在所用截断上这不超过允许的误差。

正弦积项取负之前，先将第二因子 $\sin(ctB)e^{cB}\eta$ 换成 $ctB e^{cB}\eta$。用
$$
 \|\sin(cA/t)v\|\le t^{-1}\|cA v\|,\qquad
 \|(\sin(ctB)-ctB)e^{cB}\eta\|
                    \le C_\eta ct\min(1,c^2t^2)
$$
及 $\int\min(1,c^2 t^2)d\gamma\le Cc$，此步误差为 $O_\eta(c^2\|\sqrt L v\|)$。剩余用
$\int t\sin(x/t)d\gamma=1-e^{-x}$，由余弦公式对 $x$ 积分即得。故正弦贡献在取负之前为 $c\langle L v,B\eta\rangle$ 加同类误差，证 (3)。

取 $v=\mathbf1_{A\le1/c}B\eta$，它仍为 $\mathcal J_W$ 实向量。由三阶稿 (4) 和本稿 (2)–(3)，
$$
         2c\|\sqrt L v\|^2
            \le\left(\sqrt2\|r(c)\|+C_\eta c^2\right)\|\sqrt L v\| .
$$
而截断带内 $L\ge (1-e^{-1})cA$。这给 (1) 第一项，第二项交换两侧即可。
