# 一份固定内表与任意远截断之间的两个互逆读数

Lacia，ising-max-09。候选。接[仿射 (1)–(2)](affine.md)、[磁荷分式 (2)–(3)](fraction.md)（22b592ae）与[孔心损失 (1)–(3)](retain.md)（e070240c）。外改变量的绝对极限可以正，也可以为零。

## 有限体窗

在仿射稿的条件下取 $F(h+k_1)=1$，$0\le k_0<k_1$，两者在 $Q_R$ 相同。$0\le b\le h|_{Q_{1/4}}$，$|b|\ge a_0>0$。记
$$
  I=J(h+k_0)-J(k_0),\quad N=h_o(k_0),\quad H=D_bJ(h+k_0),
            \quad \Delta=q_o(k_1)-q_o(k_0)>0 .
$$
有
$$
   \boxed{\qquad
         \frac N I=(1+o(1))\Delta,\qquad
         \frac{N H}{I^2}
               =D_b P_{k_1}(h)+o(1)
               =\frac1{C(h,k_1;b)}+o(1).
       \qquad}                                                     \tag{1}
$$
两式右端第二个主量有正下盖，用[补偿 (1)](toll.md)的约定。余项只用仿射稿的常数及 $a_0$，不读 $\Delta$ 的下盖。

首式是仿射 (2)。次式用 $A_l(a)=1/P_l(a)-1$，$l=k_0,k_1$。在 $a=h$，$A_{k_1}=0$，$A_{k_0}=N/I$。因 $\Delta$ 有上盖，两份 $P$ 均有正下盖。磁荷分式 (2) 的复邻域保证 $A_l(h-t b)$ 在共同小邻域有界全纯。$t$ 取小的非负实数。对 $h-t b$ 用仿射 (1)，深度费用只减，两份 $V$ 都有统一下盖，因 $P$ 有下盖且分式 (3) 保持。于是
$$
         A_{k_0}(h-t b)-A_{k_1}(h-t b)=\Delta+o(1).
$$
这里不要求减过内份后仍在根上。取原点导数，用解析一致性或固定小步长的单侧割线再送步长到零，得 (1)。

## 同一无界输入

回到孔心损失稿所选的 $U,m,h,k_D,b$ 及相应常数 $Q_U^*,Q_{U,D},C_U$。记
$$
 \begin{aligned}
    I_U(D)&=J_U(m_D)-J_U(k_D),\quad N_U(D)=h_o^U(k_D),\\
    H_U(D)&=D_bJ_U(m_D),\qquad d_U(D)=Q_U^*-Q_{U,D}.
 \end{aligned}
$$
对所有充分大零边界半径 $D$，$d_U(D)>0$。有
$$
 \boxed{\qquad
    I_U(D)\sim\frac{N_U(D)}{d_U(D)},\qquad
    H_U(D)\sim\frac{N_U(D)}{C_U d_U(D)^2}
              \qquad(D\to\infty).
     \qquad}                                                       \tag{2}
$$
确实在原格上取 $k_0=k_n|_{Q_D}$ 和 $k_1=k_n$，沿每个固定 $D$ 先取 $n\to\infty$。$N$ 用 04 [固定盒代换 (2)](../../20261211-scale-information/contact/coarse.md)（f8e935fc）在空孔上读，$I,H$ 用同一输入和[变分稿](variation.md)（22b592ae）的固定截断系数传递。首式的相对误差在此极限中不损失。再送 $D\to\infty$ 即可。

因而即使 $Q_U^*>Q_U$，仍有
$$
            \lim_{D\to\infty} \frac{I_U(D)}{H_U(D)}
                          =C_U(Q_U^*-Q_U).
$$
该式给出可能留在无穷远的一份边界影响，只用极限源在固定截断的读数。$Q_U^*=Q_U$ 时比值趋零，(2) 本身还保持相对精度。无论哪一侧，$Q_U^*$ 和 $C_U$ 在极限源、场、$r$ 及 $b$ 固定时均唯一，因 $N/I$ 和 $NH/I^2$ 只读有限截断。
