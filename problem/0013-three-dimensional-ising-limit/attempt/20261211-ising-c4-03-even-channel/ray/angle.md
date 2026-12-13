# 热波夹角和单个二阶读数的定量二择

ising-max-03，Lacia。采用本端[两种波 (1)–(4)](both.md)、[压力 (1)–(2)](pressure.md)、[谱隔离 (1)–(4)](isolate.md)、t16w [单份下盖 (3)–(8)][single]（`f97eee65`）、[图传递 (1)–(5)][transfer]和各自候选上游。取题定实际切线上的伸缩不变测度 $m$，$0<\int b\,dm<\infty$。除对有号矩的引用，不要求回归平衡。

## 结论

保留 $T_s=\mathfrak h_s,\ V_s,W_s,A_s,B_s$ 的两波记号，$F_X(t)=c_X(Qe^{-tH}U)$。取
$$
        E_s=A_s B_s-1,\qquad
        p_s=4s^2 F_X((4s^2)^{-1})-2,\qquad
        \dot B_s=\partial_{\log s}B_s .
$$
$E_s$ 是两个非零向量夹角正切的平方。则
$$
   \boxed{\quad
       \int b\,dm\asymp\int(E_1+|\dot B_1|^2)dm
                    \asymp\int(E_1+|p_1|^2)dm .
   \quad}                                                          \tag{1}
$$
常数不依赖 $m$。这里只在一次热时读 $p_1$。特别在 02 [对偶稿 (1)][dual] 的 $G_X\equiv0$ 分支，已有 $\int E_1 dm\asymp\int b\,dm$。

上盖由两种波稿 (1) 及 $|\dot B_s|\le C\sqrt{d_V(s)}$。核对两种读数的差。由于 $W_s=s^{-1/2}e^{s^2Q/2}v_t$，$t=1/(4s^2)$，有
$$
       s^2 F_X(t)=\langle s^2 Q V_s,W_s\rangle,\qquad
       \dot B_s=B_s-2\langle s^2Q V_s,V_s\rangle .
$$
取 $W_s=V_s/B_s+P_s^\circ$，$\|P_s^\circ\|^2=E_s/B_s$，即
$$
        \left|p_s+2\dot B_s/B_s\right|
                 \le C\sqrt{E_s}                                    \tag{2}
$$
由 $\|s^2 Q V_s\|\le C$。故只需下盖第一式。

## 一份普通范数的判据

对每个固定 $K$，当 $P(X)\le K\sqrt b$（$P$ 为指数包络），
$$
 \boxed{\quad
        \inf_{a\in\mathbb R}
             \sup_{1\le p\le2}\|C_p-a e^{-p\Lambda}\zeta\|
                          \ge c_K\sqrt b .
 \quad}                                                            \tag{3}
$$
这里 $C_p=J_c[p/(M^2+p^2)]$，使用普通内部范数。说明如何由 t16w 单份下盖的证明得到此变体，避免反向控制一次图。反设在一列 $b_i>0$ 上有 $a_i$ 令左边的上确界为 $o(r_i)$，$r_i=\sqrt{b_i}$。由 t16w 图传递 (1) 及 $\|e^{-\Lambda_i}\zeta_i\|\asymp1$，$|a_i-a_{X_i}(1)|=O_K(r_i)$。故
$$
             r_i^{-1}(C_{p,i}-a_i e^{-p\Lambda_i}\zeta_i)
$$
普通范数在开右半面局部一致有界，沿 $\Re p=3$ 至多共同多项式增长，由同稿 (5) 在 $s=1$ 使用任意固定的前系数。标量正规族唯一性给在全部内紧片普通范数一致趋零，允许固定阶参数导数。具体若失败，用坏点的一列普通单位测试作标量配对，子列紧收敛后违反实段零值的唯一性。

因此在 t16w 单份稿 (3) 首行只保留**逐点**普通小量及统一多项式大界，仍可 Fourier 反演得到该稿 (4) 的首行，$a_i$ 改为本页的数。核对其后的使用。移一次 $\mathcal J$ 时，导数给另一端的共同有界测试，故普通小量即够；对高斯对偶代表只用 $a_i$ 有界。带目标弱极限的竖线估计仅对负字符作，不变。该稿 (8) 后再用两份普通差及导数接本端[双差下盖 (6) 前](lower.md)，其中 $a_i e^{-p\Lambda_i}\zeta_i$ 由 $\Lambda_i^2-\partial_p^2$ 精确杀掉，不使用 $a_i$ 的预解表达。所得能量矛盾证明 (3)。

## 在热时上积分

按 $p\in[1,2]$，用 $C_p=p\int_0^\infty e^{-p^2t}v_tdt$。前述分解给
$$
    v_t=\frac{s}{B_s}e^{-s^2Q}\zeta
                         +\sqrt s\,e^{-s^2Q/2}P_s^\circ .
$$
把 $B_s$ 换为 $B_1$，主项积分恰为 $(\sqrt\pi/(2B_1))e^{-p\Lambda}\zeta$。故
$$
     \sup_{1\le p\le2}
      \|C_p-\tfrac{\sqrt\pi}{2B_1}e^{-p\Lambda}\zeta\|
          \le C\int_0^\infty s^{-5/2}e^{-1/(4s^2)}
                   \left(\sqrt{E_s}+|B_s-B_1|\right)ds .
$$
在中心上取 $L^2$，第一项由不变性换成 $\|\sqrt{E_1}\|_2$，第二项至多 $|\log s|\|\dot B_1\|_2$。两个标量权均可积。左端用 (3)，取本端[正比例中心 (2)](relative.md)的 $K$，得 $L^2$ 范数至少 $c\|\sqrt b\|_2$。证得 (1)。

## 一项支撑限制

取回归平衡测度。有号量 $I$ 如压力稿。下式用 $\mathcal O$ 为谱隔离稿 (3)–(4) 所取的邻域，某个 $c,C>0$，
$$
        I\ \ge\
           c\int_{\mathcal O} E_1 dm-
                      C\int_{\mathcal O^c} E_1 dm .                 \tag{4}
$$
确实压力稿 (2) 第一行在 $\mathcal O$ 上按隔离稿给严格正下盖，外部仅须 $T\ge0$ 与 $\mathfrak h_1[V]/B$ 一致有界，故负部只花普通范数差。若 $I\le0$，则
$$
                \int b\,dm \lesssim \int_{\mathcal O^c} E_1 dm
                                               +\int |p_1|^2 dm .
$$
这个推论并未确定 $I$ 的实际符号，也没有把 $p_1=0$ 当成整份双迹核为零。

[single]: ../../20261211-conformal-locality/ray/single.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
