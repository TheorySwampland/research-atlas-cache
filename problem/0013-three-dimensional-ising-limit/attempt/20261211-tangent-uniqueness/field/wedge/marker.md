# 一次标记下的有界近点读数强平均

采用 03 端[一次标记的二次收敛](../../../20261211-ising-c4-03-even-channel/curve.md)、[重权相对混合 (1)](../../../20261211-ising-c4-03-even-channel/mixing.md)、[双点合并 (1)–(3)](../../../20261211-ising-c4-03-even-channel/fusion.md)、t16y [中间标记 (5)](../../../20261211-scale-rigidity/traceprobe/weight.md#保留孔外记录)与 10 端[远端标定 (1)、(5)](../../../20261211-ising-c4-10-replica-coupling/boundary/remote.md)的候选输入。与 t16y 中间标记稿相比，此处只取一致有界的近点读数，目标是二次强收敛。

设 $Q=M_1^{H_w}$ 是用高度、宽度固定的**移动参考窗** $H_w$ 定义的真面一次标记，不是磁荷。设 $N=Q/a_1$，使其均值为面积。记
$$
        W_\epsilon(w)=\Gamma_\xi(A_\epsilon^w,H_w)/
                              E\Gamma_\xi(A_\epsilon^w,H_w),
$$
其中 $A_\epsilon^w$ 为近面的径向正磁窗，$\Gamma_\xi$ 表给定整面后的条件协方差，均用前引 03 端记号。在紧片上 $W_\epsilon(w)\,d^2w\to N(dw)$ 按确定有界权的积分在二次空间强收敛。

## 结论

设 $S_r(w)$ 为随中心平移、仅读 $B(w,C r)$ 中真面记录的有界实读数，上盖对全部小 $r$ 一致。要求对固定 $r$，它关于 $w$ 有确定的连续模，模可以随 $r$ 变化。置
$$
        m_r=E\int_{[0,1]^2} S_r(w)N(dw).
$$
则对任意紧片 $B$ 及一致有界、在位置上有固定确定连续模的随机权 $b(w)$，
$$
    \boxed{\quad
            \int_B b(w)[S_r(w)-m_r]N(dw)
                    \longrightarrow 0\quad\text{于 }L^2 .
           \quad}                                                   \tag{1}
$$
$b$ 可读整面。固定 $r$ 的连续模保证可将上述 $N$ 先换成 $W_\epsilon(w)\,d^2w$ 再送 $\epsilon\downarrow0$，先按有限片用中心值替代即可。特别 $m_{r,\epsilon}=E[S_r(w)W_\epsilon(w)]$ 与 $w$ 无关，且趋于 $m_r$。

## 保留另一枚权

只须取 $b$ 为确定位置权。随机情形在 (1) 证明以后，按同样的有限片逼近，用 $N(B)$ 的二次上盖。对固定小 $\delta>0$，先在相距至少 $\delta$ 的 $w,w'\in B$ 上，说明
$$
 \begin{aligned}
 &\left|E\left[
     (S_r(w)-m_{r,\epsilon})(S_r(w')-m_{r,\epsilon})
                       W_\epsilon(w)W_\epsilon(w')\right]\right|
       \le C_{B,\delta} r^\eta ,
 \end{aligned}                                                       \tag{2}
$$
$\epsilon\ll r\ll\delta$，$\eta>0$，常数不随 $\epsilon$ 变化。

在 $w$ 旁取半宽 $s=\sqrt r$ 的小方片。$W_\epsilon(w')$ 可以在固定 $\delta$ 下以相对误差 $O_{B,\delta}(s^\gamma)$ 换成不读此片内记录的量。为核对这一步，先在原格用半宽 $c\delta$ 的小半盒把 $A_\epsilon^{w'}$ 换成侧顶预测，减去下确界后除振幅 $U$，得 $0\le J\le1$。$U$ 只读小半盒的底面，$J$ 只读侧顶及这份底面。于是
$$
         \Gamma_\xi(A_\epsilon^{w'},H_{w'})
                          =U\Gamma_\xi(J,H_{w'}).
$$
由[点标记的振幅比较 (5)–(6)](../../../20261211-ising-c4-03-even-channel/mark.md)，最后一份协方差有只依赖固定几何的严格正下盖。参考窗若需有界替身，可先把它换成保持外配对的清洁小壳预测。改变 $w$ 的 $s$ 片内全部底面，$U,J$ 的定义均不变。$J$ 的侧顶面与参考窗的清洁壳均在 $w$ 旁某个固定比例 $\delta$ 盒外。按[任意实场相对表](../../box/posterior.md)，这些外记录的联合律只改动相对 $O_\delta(s^\gamma)$，故协方差只改动绝对同阶。用正下盖得所述相对误差。固定 $\delta$ 后，$c$ 可预先取得充分小。

在给出的外部底面任意补一份固定内表，得到所需孔外替身。此步骤不要求替身本身具有格距极限。将替身乘 $S_r(w')-m_{r,\epsilon}$，在 $W_\epsilon(w)$ 重权下对这一孔外量与 $S_r(w)$ 作相对混合，费用 $O((r/s)^\eta)$ 乘 $C E[W_\epsilon(w)W_\epsilon(w')]$。这是 [t16y 中间标记 (5)](../../../20261211-scale-rigidity/traceprobe/weight.md#保留孔外记录)的同一证明，内侧可取任意半宽 $O(r)$ 的有界面测试，外侧有号量先拆为两种符号。该处将轴站重权换成正窗重权，使用的是两个端点之间的中转分解及相对误差。现在补回原来的内表，再付 $O_\delta(s^\gamma)$ 乘同一均值。该均值在此处有固定上盖，由两标记分离比较，得到 (2)，缩小正幂即可。先固定 $r,s,\epsilon$ 传递，保留原来两端协方差、有限片读数及其积分即可。对一般有界面测试可按柱函数逼近，或只在下节给出的连续柱函数平均上使用。

对角部分 $|w-w'|<\delta$ 直接用 $S_r$ 的共同上盖及一次标记的可积二点上盖。具体地，先用边长 $\delta$ 的方片和有限相邻片，将近对贡献的上极限控于 $C_B\delta^{-2}\sup_I E[N(I)^2]$，$I$ 为边长 $C\delta$ 的方片。按 [03 双点合并](../../../20261211-ising-c4-03-even-channel/fusion.md)，这个量至多 $C'_B\delta^{2-\rho}$，$\rho<1$。先送 $\epsilon\downarrow0$，再送 $r\downarrow0$，最后令 $\delta\downarrow0$，证明 (1)。

## 正弦窗的系数

用[弱交换差稿](bracket.md)的零质量滤波窗 $a$ 及 $F_r$。令
$$
          S_r(w)=\int a_{r,x}(w) F'_r(\xi(a_{r,x}))\,d^2x .
$$
它满足以上条件，因对 $w$ 的一阶导只须付 $C/r$，而 $F'_r$ 有一致上盖。在本例
$$
                       m_r=1+O(r^\eta).                            \tag{3}
$$
事实上换元所得
$$
        m_r=E\int a_{r,0}(w) F'_r(\xi(a_{r,0}))\,N(dw).
$$
先用 $W_\epsilon$ 验证，只需平移不变性，送 $\epsilon\downarrow0$ 得等式。将 $N$ 换成 10 端[远端标记 (1)](../../../20261211-ising-c4-10-replica-coupling/boundary/remote.md#标记的局部存在)中的 $\eta_\infty$ 配对，误差 $O(r^\gamma)$。具体地，以 $r$ 为小尺度、固定高度为远尺度。可先把移动参考 $H_w$ 换成 $H_0$，因为在半径 $O(r)$ 内参考的光滑平移只改变相对 $O(r)$。后一句用清洁壳上确界差及近端振幅 $U$ 同时控制参考配对的分子误差和分母倒数，见[双点合并中更换参考](../../../20261211-ising-c4-03-even-channel/fusion.md#保留全部近端的相对误差)。再用远端标记稿 (1) 于 $B(0,C r)$ 中的记录。固定窗的有号张量权以 $\|a\|_1\|F_r'\|_\infty$ 支付，故误差所用常数一致。

替换后的量按远端标记稿 (5) 正好为 $\mathcal L(F_r(\xi(a_{r,0})))=1$。从多项式到正弦只须在每个固定 $r$ 先用指数矩和记录边际的二次密度逐阶传递，无需对幂级数在 $r$ 上求共同上盖。这证明 (3)。
