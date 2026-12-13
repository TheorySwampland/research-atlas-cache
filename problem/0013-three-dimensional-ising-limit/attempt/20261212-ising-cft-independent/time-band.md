# 对能量高频测量保留横向中段的指数余量

取[平移配对 (1)](time-pair.md)、[取壳 (1)–(5)](time-shell.md)的前提。固定 $0<a<C$ 与高频起点 $\epsilon>0$，选用[平移配对](time-pair.md)的共同总谱盒、$r_0$ 和 $\varphi_0$。再选远小的 $r>0$，$\delta=r^{3/2}$。用 $g_j$ 和真实总谱限制 $B_r$ 如[取壳稿](time-shell.md)。对固定 $A>0$，定义真实总谱乘子
$$
     m_j(P)=\frac{P^0\sqrt w}{4}\,
          \chi_{1,j}(w)\chi_{2,j}(K)
              \exp\{-A j(w-w_c)^2+i\xi(w-w_c)\}.
 \tag{1}
$$
在 $(w,K)$ 坐标取小的固定正倍 $r$ 半径的乘积盒，闭包在 $B_r$ 内。两截断按[小实盒](time-frequency.md)取，分别支在对应坐标盒内，在内区为一，$\chi_{2,j}$ 另除以积分，保持积分为一。取 $w_c$ 在 $\chi_{1,j}=1$ 的中心小段，留固定正倍 $r$ 的余量。$\chi_{1,j},\chi_{2,j}$ 对应的 $n=\lfloor c_0 r j\rfloor$，$c_0$ 仅依赖于 $\epsilon,A$ 及固定几何，可先选小。$r$ 固定后 $m_j$ 作为算子的范数有共同上盖，不读 $\xi$。

设两份 (3) 型盒向量 $B_{Y_i}(z_i)$ 的实轴中心是 $\theta_i$，$n_i=(\cos\theta_i,\sin\theta_i)$，$z_{0,i}=\theta_i+i(\lambda_*-\delta)$。若
$$
      a j\le |Y_i|\le Cj,\qquad |n_1-n_2|\le\varphi_0,\qquad
                          |z_i-z_{0,i}|\le h_0\delta,
$$
则对某 $c_1,c_2>0$ 有
$$
  \boxed{\qquad
      |\langle B_{Y_2}(z_2),m_j(\mathbf Z) B_{Y_1}(z_1)\rangle|
                     \le C_r e^{-c_1 r j},
                \qquad \epsilon j\le|\xi|\le e^{c_2 r j}.
              \qquad}
 \tag{2}
$$
这里的 $c_1,c_2$ 对所有充分小的 $r$ 可以共用。$h_0$ 仍按[单盒 (2)](time-shell.md)选。对于 $\theta_i$ 差接近 $\pi$ 的情形，可事先把整枚角中心减 $\pi$，在相反的实轴定义它自己的盒分解。(2) 本身使用的是两轴接近的分解。

## 用大谱盒上的比较证明小谱盒的估计

将[取值 (3)](time-shell.md)分别代入两槽。固定两个复圆参数 $P'_i$。各 $|p_i|=O(\delta+r^2)$，$|\nu_i|=O(r)$，故落在[平移配对 (1)](time-pair.md)允许的盘内。两个圆上的指数 $e^{S_{Y_i}}$ 模至多 $e^{C'\delta j}$，其它因子与积分长度可付只读 $r$ 的常数。剩下需在两个 $Z_{Y_i}$ 间插入 (1) 乘以六个因子
$$
              \prod_{d=0}^2
                  \frac1{(P'_{1,d}-P_d)(\overline{P'_{2,d}}-P_d)} .
 \tag{3}
$$
因 $m_j$ 严格支在 $B_r$ 内，不再有总谱硬截断。式 (3) 在该实支撑的固定正倍 $r$ 复邻域解析，模至多 $C r^{-6}$。积分以普通实谱乘子作，因而可以把该乘子连同 (1) Fourier 反演。

按[高频小实盒 (1)–(2)](time-frequency.md)，其核在允许的时间平移锥内的绝对积分至多
$C_r(1+|\xi|+j)^3$，锥外另有 $e^{-c_3 r j}$，$c_3$ 不随 $r$ 变。在锥内可用[平移配对 (1)](time-pair.md)的指数 $e^{-c_4 j}$，$c_4>0$ 在选择 $r$ 前已经固定。锥外只用[逐盒 (3)](time-cell.md)，取任意小损失低于 $\delta$，$\operatorname{Im}p_i=O(\delta+r^2)$，故范数乘积至多
$C_r(1+j)^m e^{C''\delta j}$。总上盖为
$$
       C_r(1+j)^m(1+j+|\xi|)^3
                e^{C'''\delta j}\big(e^{-c_4 j}+e^{-c_3 r j}\big).
$$
因 $\delta=o(r)$，取 $r$ 小后选 $c_2$ 足够小即得 (2)。这里很重要的一点是先在固定大小的真实谱盒上取得两槽配对的严格指数，再用 (3) 和小实盒截断，不在最初的两条割线上同时要求半径 $r$ 的支撑代价。
