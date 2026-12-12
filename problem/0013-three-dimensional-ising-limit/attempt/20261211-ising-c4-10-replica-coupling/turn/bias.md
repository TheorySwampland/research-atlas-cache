# 两种放法的比值都趋一，差要测到哪一阶

ising-max-10，Lacia。用[四颜色开边 (3)](code.md)（3899d55b）、[格点插入 (1)–(2)](insert.md)（4f488349）、[严格正性 (1)](strict.md)（700264b6）、[基本方格 (1)](face.md)（c8bc4c21）及各自候选输入。不预设题定临界磁化场已有尺度律。

## 总量和有号差

在开边稿的几何取
$$
       P_+(m,R)=E\sum_{a=0,1}X_a(i,j),\qquad
       P_-(m,R)=E\sum_{a=0,1}X_a(j,i).
$$
即第二镜奇色放在较远或较近一站的两种非负连接权。位置代表为 $(1,m,R),(1,m+1,R)$。写 $S=P_++P_-$，$D=P_+-P_-$，$k_R=\sqrt{L(0,R)}$，$G_R=E[\sigma_0\sigma_{Re_3}]$。沿任意实现切线 $X$ 的整数列，$m/R\to s>0$，置 $w=e_3+s(e_1+e_2)/\sqrt2$。有
$$
 \boxed{\begin{aligned}
    \frac{R\,S(m,R)}{k_R G_R}&\longrightarrow
            \frac{\langle T_{12}(0) U_w\rangle}
                  {4s\sqrt{t_X(1)}}=:A_X(s)>0,\\
    \frac{4D(m,R)}{k_R^2}&\longrightarrow
            \frac{t_X(\sqrt{1+s^2})-s^2v_X(\sqrt{1+s^2})}
                      {(1+s^2)t_X(1)}=:B_X(s).
 \end{aligned}}                                                     \tag{1}
$$
$U_w$ 是严格正性稿的连续对角线差，$t,v$ 为同一切线的两剪切。尤其
$$
 \boxed{\qquad
       \frac{G_R}{R k_R}\,
               \frac{P_+(m,R)-P_-(m,R)}{P_+(m,R)+P_-(m,R)}
                \longrightarrow \frac{B_X(s)}{4A_X(s)} .
             \qquad}                                                \tag{2}
$$
在 $m/R$ 的任何正紧段上，
$$
            P_\pm\asymp k_R G_R/R,\qquad
        \left|\frac{P_+}{P_-}-1\right|
                     \le C R k_R/G_R \le R^{-2+2\beta+o(1)}.       \tag{3}
$$
这用[整格量级 (2)](tail.md) 的 $k_R=R^{-3+o(1)}$ 和严格滑动幂 $G_R\gtrsim R^{-2\beta}$。一致性也可直接反设并抽一条实现列和极限比例，按 (1) 矛盾。若 C 失败，可取一条实现列使 $s=1$ 时 (2) 右边严格负，故 (3) 中 $Rk_R/G_R$ 的**真实大小**不能省掉。光有逐项常数近似、两边等价或某个较弱的正幂相对误差均未触及这一项。

## 总量精确读入一格差分

差的等式 $4D=L(m,R)$ 是开边稿 (3)。说明总量。对 $i$ 的两个第二镜侧号 $\pm$，令 $A_i^\pm$ 是各自第一镜两站的自旋半差（正减负），$C_i^\pm$ 是半和。同样定义 $j$ 处。于是
$$
   Z_{10,i}=(A_i^++A_i^-)/2,\quad Z_{11,i}=(-A_i^++A_i^-)/2,\quad
   Z_{00,i}=(C_i^++C_i^-)/2,\quad Z_{01,i}=(C_i^+-C_i^-)/2.
$$
根 $U$ 是负的基本方格差。每个 $X_a$ 的期望等于根同相应两色单项式的配对除二。按上式展开，再用 $U$ 在第二镜下为奇，得到
$$
                   S=-\tfrac12 E[U(A_i^+ C_j^-+ A_j^+ C_i^-)] .
$$
同侧的近距乘积恰消，剩下的两磁点在第二镜两边，尺度极限分别为 $x=(0,s,1),\ y=(0,-s,1)$。每个第一镜半差用真实一格差分稿 (2)，半和仅平均固定平移。故 (1) 首行极限等于
$$
          -\frac{\partial_{x_1}\langle T_{12}(0) X(x)X(y)\rangle}
                   {2\sqrt{t_X(1)}} .
$$
令 $G_{ij}=\langle T_{ij}(0)X(x)X(y)\rangle$。镜像与磁点交换给 $\partial_{y_1}G_{12}=-\partial_{x_1}G_{12}$。把 $x,y$ 从第二轴同时转向第一轴，转角微分给 $2s\partial_{x_1}G_{12}=G_{22}-G_{11}$。同一转动取四十五度，$\langle T_{12}(0)U_w\rangle=G_{11}-G_{22}$，即得所称常数和严格正性。

## 判别边界

由基本方格稿，完整 Comparator C 等价于 (2) 左边在 $m=R$ 时下极限非负。若 C 成立，则每个 $s>0$ 上 $B_X(s)=(1-s^2)/(1+s^2)^4$。若 C 失败，一条非固定见证在一附近的整个开段给负偏差。两种情形均有 (3)。未证 (2) 在对角线的实际下盖。
